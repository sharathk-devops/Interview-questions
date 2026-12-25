"""
Automatic Answer Recorder — zero dependencies (Python standard library only).

Every time a candidate runs a Python starter or SQL runner, this saves:
  1. submissions/history.jsonl           (chronological log of every attempt)
  2. submissions/latest/<problem>.py|sql (latest code snapshot)
  3. submissions/latest_answers.md       (clean Markdown report for interviewer)
  4. vinay_singh_answers.zip             (fresh downloadable archive)
"""

from datetime import datetime, timezone
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SUB_DIR = ROOT / "submissions"
LATEST_DIR = SUB_DIR / "latest"
HISTORY_FILE = SUB_DIR / "history.jsonl"
REPORT_FILE = SUB_DIR / "latest_answers.md"
CANDIDATE_NAME = "Vinay Singh"


def _write_markdown_report():
    if not HISTORY_FILE.exists():
        return

    latest_by_problem = {}
    counts = {}
    for line in HISTORY_FILE.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        entry = json.loads(line)
        pid = entry["problem"]
        counts[pid] = counts.get(pid, 0) + 1
        latest_by_problem[pid] = entry

    lines = [
        f"# Recorded Interview Answers — {CANDIDATE_NAME}",
        "",
        f"- **Total Problems Attempted:** {len(latest_by_problem)} / 8",
        f"- **Last Updated (UTC):** `{datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')}`",
        "",
        "| Problem | Runs | Last Status | Last Timestamp (UTC) |",
        "|---|---:|---|---|",
    ]
    for pid in sorted(latest_by_problem):
        e = latest_by_problem[pid]
        lines.append(f"| `{pid}` | {counts[pid]} | `{e['status']}` | `{e['timestamp_utc']}` |")

    for pid in sorted(latest_by_problem):
        e = latest_by_problem[pid]
        lang = "sql" if e["ext"] == ".sql" else "python"
        lines.extend([
            "",
            "---",
            f"## `{pid}` ({counts[pid]} run(s) — last: `{e['status']}` at `{e['timestamp_utc']}`)",
            "",
            "### Latest Code / Query",
            f"```{lang}",
            e["code"].rstrip(),
            "```",
            "",
            "### Latest Output",
            "```text",
            (e["output"] or "(no output)").rstrip(),
            "```",
        ])
        if e.get("error"):
            lines.extend([
                "",
                "### Error",
                "```text",
                e["error"].rstrip(),
                "```",
            ])

    REPORT_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def record_attempt(problem_id: str, source_path, output_text: str = "", error_text: str = "", status: str = "OK"):
    try:
        src = Path(source_path)
        ext = src.suffix.lower() or ".txt"
        code = src.read_text(encoding="utf-8") if src.exists() else ""

        SUB_DIR.mkdir(parents=True, exist_ok=True)
        LATEST_DIR.mkdir(parents=True, exist_ok=True)
        (LATEST_DIR / f"{problem_id}{ext}").write_text(code, encoding="utf-8")

        entry = {
            "candidate": CANDIDATE_NAME,
            "problem": problem_id,
            "ext": ext,
            "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC"),
            "status": status,
            "code": code,
            "output": output_text,
            "error": error_text,
        }
        with HISTORY_FILE.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")

        _write_markdown_report()
        from submit import make_zip
        make_zip()
        print(f"[Recorded] {problem_id} -> submissions/latest_answers.md & vinay_singh_answers.zip")
    except Exception as exc:
        print(f"[Recorder note] Could not save snapshot: {exc}")
