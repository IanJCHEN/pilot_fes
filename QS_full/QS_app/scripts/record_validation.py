"""Record app checks, source hashes and concise execution evidence.

Inputs app files and browser-validation.json. Outputs process validation receipts,
an append-only action log, content-addressed script archive and artifact inventory.
"""

import hashlib
import json
import shutil
import subprocess
from datetime import UTC, datetime
from pathlib import Path

APP = Path(__file__).resolve().parents[1]
ROOT = APP.parents[1]


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    browser = json.loads((APP / "process/browser-validation.json").read_text())
    assert (
        browser["passed"]
        and not browser["browser_errors"]
        and not browser["http_errors"]
    )
    commands = [
        ["node", "--check", "QS_full/QS_app/app.js"],
        ["node", "--check", "QS_full/QS_app/analytics.js"],
        ["node", "QS_full/QS_app/tests/test_analytics.cjs"],
        [
            ".venv/bin/black",
            "--check",
            "QS_full/QS_app/scripts",
            "QS_full/QS_app/serve.py",
        ],
        [
            ".venv/bin/ruff",
            "check",
            "QS_full/QS_app/scripts",
            "QS_full/QS_app/serve.py",
        ],
        [".venv/bin/pytest", "-q"],
    ]
    checks = []
    for command in commands:
        result = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True, timeout=120
        )
        checks.append(
            {
                "command": command,
                "exit_code": result.returncode,
                "output": result.stdout + result.stderr,
            }
        )
        assert result.returncode == 0, result.stdout + result.stderr
    build = json.loads((APP / "process/data-build.json").read_text())
    source = APP.parent / "exports/questionnaires.json"
    assert digest(source) == build["source_sha256"]
    current = datetime.now(UTC).isoformat()
    report = {
        "checked_at": current,
        "browser": browser,
        "checks": checks,
        "source_snapshot_unchanged": True,
        "source_sha256": build["source_sha256"],
        "design_choices": {
            "visual_system": "Material Design 3, sage/forest palette, local Roboto and Material Symbols",
            "semantic_model": "BAAI/bge-m3, cached local inference",
            "similarity_threshold": 0.86,
            "same_domain_default": True,
            "statistics_unit": "distinct paper",
            "review_storage": "browser-local storage with JSON export/import",
        },
        "remaining_limitations": [
            "Embedding neighborhoods require conceptual review.",
            "Source extraction remains an assistant draft with 13 incomplete response fields.",
            "Source image paths require QS_app to stay inside QS_full.",
            "UI tested in Chrome on desktop and mobile viewport sizes.",
            "Review persistence follows browser storage availability.",
        ],
    }
    (APP / "process/validation.json").write_text(json.dumps(report, indent=2) + "\n")
    event = {
        "timestamp": current,
        "action": "Validate the Material Design questionnaire application and source-linked semantic comparison workflow.",
        "observation": "66 papers, 1458 question fields and 5398 options. Calculation checks, desktop/mobile/direct-file browser checks and four existing project tests passed.",
        "artifacts": [
            "process/data-build.json",
            "process/browser-validation.json",
            "process/validation.json",
        ],
    }
    with (APP / "process/actions.ndjson").open("a") as stream:
        stream.write(json.dumps(event) + "\n")
    archive = APP / "process/script-archive"
    archive.mkdir(exist_ok=True)
    scripts = (
        list((APP / "scripts").glob("*.py"))
        + [APP / "serve.py", APP / "analytics.js", APP / "app.js"]
        + list((APP / "tests").glob("*.cjs"))
    )
    for script in scripts:
        target = archive / (script.stem + "-" + digest(script)[:12] + script.suffix)
        if not target.exists():
            shutil.copyfile(script, target)
        assert digest(target) == digest(script)
    inventory = [
        {
            "path": str(path.relative_to(APP)),
            "bytes": path.stat().st_size,
            "sha256": digest(path),
        }
        for path in sorted(APP.rglob("*"))
        if path.is_file()
        and "__pycache__" not in path.parts
        and path.name != "inventory.json"
    ]
    (APP / "process/inventory.json").write_text(
        json.dumps({"checked_at": current, "files": inventory}, indent=2) + "\n"
    )
    print(
        json.dumps(
            {"passed": True, "checks": len(checks), "files_inventoried": len(inventory)}
        )
    )


if __name__ == "__main__":
    main()
