"""Run the installed scholar-rag engine against this project's own store."""

import argparse
import os
import runpy
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_only_connection():
    """Open an existing project corpus without creating or modifying its schema."""
    path = ROOT / ".scholar-rag/corpus.sqlite"
    connection = sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)
    connection.row_factory = sqlite3.Row
    return connection


def open_project_index():
    """Keep an unbuilt index from terminating the MCP process."""
    import lancedb

    path = ROOT / ".scholar-rag/index"
    if not path.is_dir():
        raise ValueError(
            "Project index unavailable. Define the source corpus and build its index."
        )
    database = lancedb.connect(str(path))
    return database.open_table("chunks")


def skill_root():
    configured = os.environ.get("SCHOLAR_SKILL_ROOT")
    candidates = (
        [Path(configured)]
        if configured
        else [
            Path.home() / ".codex/open-scholar-skill",
            Path.home() / ".claude/plugins/open-scholar-skill",
        ]
    )
    for candidate in candidates:
        if (candidate / ".claude/skills/scholar-rag/assets/mcp_server.py").is_file():
            return candidate.resolve()
    raise RuntimeError(
        "Install Open Scholar Skill or set SCHOLAR_SKILL_ROOT to its checkout."
    )


def prepare_engine():
    assets = skill_root() / ".claude/skills/scholar-rag/assets"
    os.environ["SCHOLAR_RAG_DIR"] = str(ROOT / ".scholar-rag")
    os.environ["SCHOLAR_KNOWLEDGE_DIR"] = str(ROOT / ".scholar-knowledge")
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(assets))
    return assets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "command",
        choices=(
            "serve",
            "status",
            "ingest",
            "extract",
            "chunk_embed",
            "query",
            "graphrag",
            "citations",
            "keywords",
            "semantic",
            "zotero_reader",
        ),
    )
    args, remaining = parser.parse_known_args()
    assets = prepare_engine()
    module = {"serve": "mcp_server", "status": "store"}.get(args.command, args.command)
    if args.command == "serve":
        # Query.py itself uses local-only retrieval. Check model readiness separately
        # with validate_toolchain.py so stats remain accessible before ingestion.
        from huggingface_hub import snapshot_download

        model = os.environ.get("EMBED_MODEL", "BAAI/bge-m3")
        if Path(model).is_dir():
            os.environ["HF_HUB_OFFLINE"] = "1"
            os.environ["TRANSFORMERS_OFFLINE"] = "1"
        else:
            try:
                snapshot_download(model, local_files_only=True)
            except FileNotFoundError:
                pass
            else:
                os.environ["HF_HUB_OFFLINE"] = "1"
                os.environ["TRANSFORMERS_OFFLINE"] = "1"
        import query
        import store

        store.connect = read_only_connection
        query._open_table = open_project_index
    sys.argv = [str(assets / f"{module}.py"), *remaining]
    runpy.run_path(sys.argv[0], run_name="__main__")


if __name__ == "__main__":
    main()
