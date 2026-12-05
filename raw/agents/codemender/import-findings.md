> [!WARNING]
>
> **Preview**
>
>
> This product or feature is
>
> subject to the "Pre-GA Offerings Terms" in the General Service Terms section
> of the [Service Specific
> Terms](https://docs.cloud.google.com/terms/service-terms#1).
>
> Pre-GA products and features are available "as is" and might have limited support.
>
> For more information, see the
> [launch stage descriptions](https://cloud.google.com/products/#product-launch-stages).

If you already use third-party static analysis or vulnerability scanning tools, you can import findings directly into CodeMender to proceed immediately to verification and patching.

## Import security reports

CodeMender parses external security reports and registers findings in its local database.

### Import a JSON findings file

To import findings from a JSON file, use the `--file` (or `-f`) flag. The JSON
file contains an array of findings, such as the following:

```json
[
  {
    "source_id": "wiz-issue-001",
    "scanner": "Wiz Green Agent",
    "file_path": "src/auth/session_manager.py",
    "start_line": 42,
    "end_line": 47,
    "snippet": "cursor.execute(\"SELECT * FROM users WHERE id = \" + user_id)",
    "title": "SQL Injection",
    "message": "Raw user input concatenated in SQL query",
    "severity": "HIGH",
    "scanner_severity": "HIGH",
    "vuln_type": "CWE-89",
    "labels": ["SAST", "REACHABLE"],
    "triage_status": "OPEN",
    "remediation": [
      "Replace string concatenation with parameterized query bindings."
    ],
    "suppression_guidance": ""
  }
]
```

Each finding supports the following fields:

- `file_path` (required): the path to the affected file inside the project directory.
- `start_line` and `end_line`: the first and last lines of the vulnerable code. A finding can span several lines. For a single line, you can set `line` instead of `start_line` and `end_line`.
- `snippet`: the vulnerable code. If a finding has neither a line range nor a snippet, it covers the whole file, and `cm fix` searches the file for the vulnerable code.
- `title`, `message`, `analysis`, `vuln_type`, and `vuln_id`: a description of the finding. Each finding needs at least one of these fields.
- `severity`: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, or `INFO`. The default is `MEDIUM`.
- `source_id` (aliases: `external_id`, `id`, `rule_id`, `ruleId`): an external scanner identifier that `cm report import --format json` returns alongside the generated `finding_id`.
- `scanner` (alias: `source`), `scanner_severity` (alias: `external_severity`), `labels` (alias: `tags`), `triage_status` (aliases: `triage`, `verdict`), `remediation` (aliases: `remediation_guidance`, `remediation_steps`, `recommendation`), and `suppression_guidance` (aliases: `suppression`, `suppression_steps`): external scanner triage and remediation metadata. CodeMender preserves these fields in the finding's analysis and forwards them to `cm fix` so the fix agent sees scanner severity, labels, remediation steps, and suppression guidance.

You can also import a SARIF 2.1.0 report or a CSV file. For SARIF files,
CodeMender reads `result.properties` (`id`, `external_id`,
`source_id`, `severity`, `labels`, `tags`, `triage_status`, `remediation`,
`suppression_guidance`), `result.guid`, `result.ruleId`, `result.suppressions`,
`run.tool.driver.name`, and matching `rules[].help` metadata. A CSV file needs a
header row that includes `file_path` and at least one of the other fields, such
as a file that you exported with `cm report --format csv`. For the formats that
your CLI release supports, run `cm report import --help`.

Run the import command:

```bash
cm report import --file ./findings.json
```

### Emit a JSON mapping for CI/CD correlation

In automated pipelines, pass `--format json` to print a structured mapping from
each input finding's 0-based `input_index` and external `source_id` to its
persisted CodeMender `finding_id`:

```bash
cm report import --file ./findings.json --project-dir . --format json
```

With `--format json`, warnings and skipped-finding notices go to standard error
so standard output contains only the JSON payload:

```json
{
  "session_id": "import_1732995000",
  "imported_count": 1,
  "findings": [
    {
      "input_index": 0,
      "source_id": "wiz-issue-001",
      "file_path": "src/auth/session_manager.py",
      "line": 42,
      "start_line": 42,
      "end_line": 47,
      "severity": "HIGH",
      "title": "SQL Injection",
      "finding_id": "d4a8e2bc-1234-4567-89ab-cdef01234567",
      "status": "OPEN"
    }
  ]
}
```

If a finding already exists in the local database, `finding_id` returns the
existing deduplicated ID and `status` reflects its stored status. You can pipe
the output directly into `jq` and `cm fix`:

```bash
FINDING_ID=$(cm report import -f ./findings.json --format json \
    | jq -r '.findings[0].finding_id')
cm fix "$FINDING_ID" --yes
```

For a complete GitHub Actions workflow that imports Wiz Green Agent findings,
forwards full triage context, validates patches with repository tests, and
respects non-patching suppression outcomes, see [Remediate Wiz findings with
GitHub Actions](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents/codemender/integrate-with-cicd#wiz-github-actions).

### Interactive import mode

If you don't have a JSON file, you can run the import command without the
`--file` flag to enter an interactive wizard in your terminal:

```bash
cm report import
```

Follow the prompts to enter the path, line number, severity, and description for
each finding. Enter `q` at any prompt to finish and save.

## Process imported findings

After importing external findings:

1. Use the `finding_id` values returned by `cm report import --format json`, or run `cm report` to list registered findings and obtain their `<finding-id>` values.
2. Optional: Run verification on an imported finding to generate a proof-of-concept exploit:

   ```bash
   cm verify FINDING_ID
   ```
3. Generate and validate a security patch for the finding:

   ```bash
   cm fix FINDING_ID
   ```