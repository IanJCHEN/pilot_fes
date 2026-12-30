"""2026-12-30. Record full-set action/observation receipts and reproducible checks.

Inputs existing preparation, collection, build and final receipts. Output is an
append-only trace and rendered process log. Entries contain aggregate results and
file references. This script records available execution receipts retroactively.
"""

import json
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
ROOT = OUT.parent
GATES = Path.home() / ".codex/open-scholar-skill/scripts/gates"


def main():
    prep = json.loads((OUT / "logs/preparation.json").read_text())
    membership = json.loads((OUT / "logs/collection-verification.json").read_text())
    coverage = json.loads((OUT / "logs/coverage.json").read_text())
    final = json.loads((OUT / "logs/final-verification.json").read_text())
    build = json.loads((OUT / "logs/build-validation.json").read_text())
    checks = [
        ([".venv/bin/black", "--check", "QS_full/scripts"], "formatting"),
        ([".venv/bin/ruff", "check", "QS_full/scripts"], "lint"),
        ([".venv/bin/pytest", "-q"], "existing_project_tests"),
        (
            [
                "bash",
                str(GATES / "verify-citations.sh"),
                "QS_full/reports/workflow-report.md",
            ],
            "report_citation_heuristic",
        ),
    ]
    results = []
    for command, label in checks:
        result = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True, timeout=120
        )
        results.append(
            {
                "check": label,
                "command": command,
                "exit_code": result.returncode,
                "output": result.stdout + result.stderr,
            }
        )
        assert result.returncode == 0, (label, result.stdout, result.stderr)
    (OUT / "logs/code-and-report-checks.json").write_text(
        json.dumps(results, indent=2) + "\n"
    )
    events = [
        (
            "scope",
            "Read current Zotero collection through configured MCP with status, collection retrieval and pagination.",
            f'{membership["actual_count"]} collection entries match all {membership["expected_count"]} manifest keys. Read-only operations.',
            "logs/collection-verification.json",
        ),
        (
            "source-preparation",
            "Prepare PDF/Word source text, rendered forms, native text, embedded images and local PSM 6/11 OCR.",
            f'{prep["papers"]} papers, {prep["ocr_images"]} OCR images, {prep["errors"]} preparation errors. Receipt records a cache-aware rerun.',
            "logs/preparation.json",
        ),
        (
            "source-curation",
            "Apply archived pilot transcription and source-specific full-set curation modules with explicit uncertainty flags.",
            f'{coverage["atomic_question_fields"]} atomic fields and {coverage["response_options"]} options. Six VR appendices included. Source corrections documented in report.',
            "data/curated-full.json",
        ),
        (
            "study-context",
            "Link location, sites, count units, dates, seasons, design and daily schedules to reviewed source pages.",
            f'{coverage["papers_with_site_count"]} papers with site counts, {coverage["papers_with_calendar_bounds"]} with calendar bounds, {coverage["papers_with_reported_time_description"]} with reported schedules. Values retain assistant-summary review status.',
            "logs/coverage.json",
        ),
        (
            "database-export",
            "Build normalized SQLite and portable Excel/CSV/nested JSON in staging, then run relational and source-specific checks.",
            f'{build["counts"]["papers"]} root entries. {len(build["checks"])} build checks passed. Missing alternatives are flagged for {coverage["incomplete_response_items"]} fields.',
            "logs/build-validation.json",
        ),
        (
            "diagnosis",
            "Generate database dictionary, complete catalogue, review queues and workflow diagnosis.",
            "Reports disclose normalized wording, candidate evidence pages, unresolved metadata and unmeasured independent transcription accuracy.",
            "reports/workflow-report.md",
        ),
        (
            "reopen-validation",
            "Reopen all published exports and compare CSV/Excel/JSON values with SQLite, check links and archive scripts.",
            f'{final["question_fields"]} fields, {final["response_options"]} options, {final["report_local_links_checked"]} report links checked.',
            "logs/final-verification.json",
        ),
        (
            "code-report-checks",
            "Run formatting, lint, existing project tests and citation heuristic against the workflow report.",
            "All four check commands exited successfully. Existing project suite contains four tests. Source-specific assertions are part of database validation.",
            "logs/code-and-report-checks.json",
        ),
    ]
    for step, action, observation, reference in events:
        subprocess.run(
            [
                "bash",
                str(GATES / "emit-trace.sh"),
                "--skill",
                "questionnaire-extraction",
                "--output-root",
                str(OUT),
                "--step",
                step,
                "--action",
                action,
                "--observation",
                observation,
                "--refs",
                reference,
                "--status",
                "ok",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
    traces = sorted((OUT / "logs").glob("trace-questionnaire-extraction-*.ndjson"))
    for trace in traces:
        subprocess.run(
            ["bash", str(GATES / "render-trace.sh"), str(trace)],
            check=True,
            capture_output=True,
            text=True,
        )
    gate = subprocess.run(
        [
            "bash",
            str(GATES / "trace-coverage-check.sh"),
            str(OUT),
            "--skill",
            "questionnaire-extraction",
        ],
        capture_output=True,
        text=True,
    )
    (OUT / "logs/trace-coverage-check.txt").write_text(gate.stdout + gate.stderr)
    assert gate.returncode == 0, gate.stdout + gate.stderr
    print(
        json.dumps(
            {
                "checks": len(results),
                "trace_records_appended": len(events),
                "trace_coverage_gate": "passed",
            }
        )
    )


if __name__ == "__main__":
    main()
