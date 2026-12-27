#!/usr/bin/env python3
"""Split-tree push of _site/ to gh-pages via Git Data API (classic PAT).

Builds one tree per directory (bottom-up), so every POST /git/trees stays
small. Idempotent: re-POSTing identical blob/tree content returns the same
SHA. State (dir -> tree sha, uploaded count) is checkpointed to
hidden_files/split_push_state.json after every directory so a stopped run
can resume without redoing completed trees.

Iron rules: any HTTP 403 or 5xx response -> stop immediately, no retry.
HTTP 422 on tree creation is treated as "referenced blob missing":
upload that directory's blobs, then retry that tree once.
Network timeouts on blob/tree POSTs may be retried (idempotent).
"""
import base64, hashlib, json, pathlib, sys, urllib.error, urllib.request
sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

API = "https://api.github.com"
REPO = "doggy8088/gemini-enterprise-agent-platform-zh-tw"
ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
STATE = ROOT / "hidden_files" / "split_push_state.json"
MSG = "2026-12-05 更新檢查：3,205 頁上線（6 新增、252 更新、4 移除，拆 tree 整站重推）"

class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a): raise RuntimeError("redirect refused")

class StopPush(Exception):
    pass

def req(method, path, payload=None, timeout=120):
    data = json.dumps(payload).encode() if payload is not None else None
    idempotent = method == "POST" and ("/git/trees" in path or "/git/blobs" in path)
    attempts = 3 if idempotent else 1
    last_err = None
    for _ in range(attempts):
        r = urllib.request.Request(API + path, data=data, method=method,
            headers={"Accept": "application/vnd.github+json", "Content-Type": "application/json"})
        add_surrogate_to_request(r, "custom.github", allowed_hosts=["api.github.com"])
        try:
            with urllib.request.build_opener(NR()).open(r, timeout=timeout) as resp:
                return resp.status, read_json_response(resp)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", "replace")[:400]
            if e.code == 403 or e.code >= 500:
                raise StopPush(f"HTTP {e.code} on {method} {path}: {body}")
            return e.code, body
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            last_err = e
            print(f"network error on {method} {path}: {e}; retrying (idempotent)", flush=True)
    raise StopPush(f"network error persisted on {method} {path}: {last_err}")

def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def save_state(st):
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1))

def site_fingerprint(file_sha):
    """Hash of the current _site content (path + blob sha per file).
    The checkpointed trees are only valid for the exact _site they were
    built from; a fingerprint mismatch means the site was rebuilt since,
    so stale trees must be discarded (2026-12-05 lesson: resuming from a
    Dec 2 state pushed an unchanged tree and created an empty commit)."""
    h = hashlib.sha256()
    for rel in sorted(file_sha):
        h.update(rel.encode())
        h.update(file_sha[rel].encode())
    return h.hexdigest()

def main():
    st = {"trees": {}, "uploaded_blobs": 0, "tree_posts": 0}
    if STATE.exists():
        st = json.loads(STATE.read_text())
        print(f"resuming: {len(st['trees'])} trees already built, "
              f"{st['uploaded_blobs']} blobs uploaded", flush=True)

    files = sorted(p for p in SITE.rglob("*") if p.is_file())
    print(f"{len(files)} files in _site", flush=True)

    # local blob sha per file
    file_sha = {}   # relpath -> sha
    sha_path = {}   # sha -> abspath (representative)
    for p in files:
        rel = str(p.relative_to(SITE))
        s = blob_sha(p.read_bytes())
        file_sha[rel] = s
        sha_path.setdefault(s, p)

    fp = site_fingerprint(file_sha)
    if st.get("fingerprint") and st["fingerprint"] != fp:
        print("site fingerprint changed since checkpoint: discarding "
              f"{len(st['trees'])} stale trees (blobs already on GitHub stay valid)",
              flush=True)
        st["trees"] = {}
    st["fingerprint"] = fp
    save_state(st)

    # directory hierarchy: dir -> {files: [name], subdirs: [name]}
    dirs = {}
    def ensure(d):
        return dirs.setdefault(d, {"files": [], "subdirs": set()})
    for rel in file_sha:
        parts = rel.split("/")
        d = "/".join(parts[:-1])
        ensure(d)["files"].append(parts[-1])
        # register ancestor chain
        for i in range(len(parts) - 1):
            parent = "/".join(parts[:i])
            child = parts[i]
            ensure(parent)["subdirs"].add(child)
            ensure("/".join(parts[:i + 1]))
    ensure("")
    print(f"{len(dirs)} directories", flush=True)

    uploaded_this_run = 0
    def upload_blob(sha):
        nonlocal uploaded_this_run
        p = sha_path[sha]
        status, blob = req("POST", f"/repos/{REPO}/git/blobs",
                           {"content": base64.b64encode(p.read_bytes()).decode(),
                            "encoding": "base64"})
        if status != 201 or blob["sha"] != sha:
            raise StopPush(f"blob upload mismatch for {p}: status={status}")
        uploaded_this_run += 1
        st["uploaded_blobs"] += 1

    def create_tree(d, entries):
        """POST one tree; on 422 upload this dir's file blobs and retry once."""
        for attempt in (1, 2):
            status, t = req("POST", f"/repos/{REPO}/git/trees", {"tree": entries})
            st["tree_posts"] += 1
            if status == 201:
                return t["sha"]
            if status == 422 and attempt == 1:
                print(f"  422 in dir '{d}' -> uploading its blobs and retrying", flush=True)
                for name in dirs[d]["files"]:
                    rel = f"{d}/{name}" if d else name
                    upload_blob(file_sha[rel])
                continue
            raise StopPush(f"tree creation failed in dir '{d}': HTTP {status}: {t}")
        raise StopPush(f"tree creation failed in dir '{d}' after blob upload retry")

    # bottom-up: deepest directories first
    order = sorted(dirs.keys(), key=lambda d: (d == "", -d.count("/")))
    for d in order:
        if d in st["trees"]:
            continue
        entries = []
        for name in sorted(dirs[d]["files"]):
            rel = f"{d}/{name}" if d else name
            p = SITE / rel
            mode = "100755" if (p.stat().st_mode & 0o111) else "100644"
            entries.append({"path": name, "mode": mode, "type": "blob", "sha": file_sha[rel]})
        for sub in sorted(dirs[d]["subdirs"]):
            subdir = f"{d}/{sub}" if d else sub
            entries.append({"path": sub, "mode": "040000", "type": "tree",
                            "sha": st["trees"][subdir]})
        sha = create_tree(d, entries)
        st["trees"][d] = sha
        save_state(st)
        if len(st["trees"]) % 50 == 0:
            print(f"trees built: {len(st['trees'])}/{len(dirs)}", flush=True)

    root_tree = st["trees"][""]
    print(f"root tree: {root_tree}", flush=True)
    print(f"tree POSTs this state: {st['tree_posts']}, blobs uploaded total: {st['uploaded_blobs']} "
          f"(this run: {uploaded_this_run})", flush=True)

    _, ref = req("GET", f"/repos/{REPO}/git/ref/heads/gh-pages")
    parent = ref["object"]["sha"]
    print("gh-pages HEAD before:", parent, flush=True)
    _, c = req("POST", f"/repos/{REPO}/git/commits",
               {"message": MSG, "tree": root_tree, "parents": [parent]})
    status, _r = req("PATCH", f"/repos/{REPO}/git/refs/heads/gh-pages", {"sha": c["sha"]})
    print("RESULT parent:", parent)
    print("RESULT gh-pages ->", c["sha"])
    print("RESULT root_tree:", root_tree)
    print("RESULT blobs_uploaded_total:", st["uploaded_blobs"], "(this run:", uploaded_this_run, ")")
    print("RESULT tree_posts:", st["tree_posts"])

if __name__ == "__main__":
    try:
        main()
    except StopPush as e:
        print("STOPPED:", e, flush=True)
        sys.exit(3)
