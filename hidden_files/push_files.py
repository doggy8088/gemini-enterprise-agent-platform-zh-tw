#!/usr/bin/env python3
"""Push an explicit list of workspace files to main in one commit via
Git Data API (classic PAT). Usage: push_files.py "<message>" <file> [<file>...]"""
import base64, concurrent.futures, json, pathlib, sys, urllib.error, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://api.github.com"
REPO = "doggy8088/gemini-enterprise-agent-platform-zh-tw"
ROOT = pathlib.Path(__file__).resolve().parent.parent

class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")

def req(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    r = urllib.request.Request(API + path, data=data, method=method,
        headers={"Accept": "application/vnd.github+json", "Content-Type": "application/json"})
    add_surrogate_to_request(r, "custom.github", allowed_hosts=["api.github.com"])
    try:
        with urllib.request.build_opener(NR()).open(r, timeout=120) as resp:
            return resp.status, read_json_response(resp)
    except urllib.error.HTTPError as e:
        print(method, path, e.code, e.read().decode("utf-8", "replace")[:300], flush=True); raise

def main():
    msg, files = sys.argv[1], sys.argv[2:]
    _, ref = req("GET", f"/repos/{REPO}/git/ref/heads/main")
    parent = ref["object"]["sha"]
    _, pc = req("GET", f"/repos/{REPO}/git/commits/{parent}")
    def make_blob(f):
        _, blob = req("POST", f"/repos/{REPO}/git/blobs",
                      {"content": base64.b64encode((ROOT / f).read_bytes()).decode(), "encoding": "base64"})
        return {"path": f, "mode": "100644", "type": "blob", "sha": blob["sha"]}
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        tree = list(ex.map(make_blob, files))
    _, t = req("POST", f"/repos/{REPO}/git/trees", {"tree": tree, "base_tree": pc["tree"]["sha"]})
    _, c = req("POST", f"/repos/{REPO}/git/commits", {"message": msg, "tree": t["sha"], "parents": [parent]})
    req("PATCH", f"/repos/{REPO}/git/refs/heads/main", {"sha": c["sha"]})
    print("main ->", c["sha"][:8], f"({len(files)} files)")

if __name__ == "__main__":
    main()
