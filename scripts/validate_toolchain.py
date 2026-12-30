"""Validate dependencies, both MCP transports, and optional offline retrieval."""

import argparse
import asyncio
import importlib
import importlib.metadata
import json
import os
import subprocess
import sys
import tempfile
import tomllib
from datetime import UTC, datetime
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from scholar_rag import ROOT, prepare_engine, skill_root


def tool_json(result):
    if result.isError:
        message = " ".join(part.text for part in result.content if part.type == "text")
        raise RuntimeError(message)
    text = next((part.text for part in result.content if part.type == "text"), None)
    if text is not None:
        return json.loads(text)
    return result.structuredContent


async def validate_mcp(name, entry):
    parameters = StdioServerParameters(
        command=entry["command"],
        args=entry["args"],
        cwd=ROOT,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    async with stdio_client(parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            listed = await session.list_tools()
            report = {
                "tool_count": len(listed.tools),
                "tools": sorted(t.name for t in listed.tools),
            }
            if name == "scholar-rag":
                expected = {
                    "rag_search",
                    "rag_stats",
                    "rag_get_document",
                    "rag_neighbors",
                }
                assert set(report["tools"]) == expected
                stats = tool_json(await session.call_tool("rag_stats", {}))
                assert Path(stats["corpus_path"]) == ROOT / ".scholar-rag/corpus.sqlite"
                report["stats"] = stats
                if stats["status"] == "corpus-missing":
                    search = await session.call_tool(
                        "rag_search", {"query": "toolchain validation", "k": 1}
                    )
                    assert (
                        search.isError
                    ), "An unbuilt corpus must report retrieval unavailable."
                    assert (
                        tool_json(await session.call_tool("rag_stats", {}))["status"]
                        == "corpus-missing"
                    )
                    report["retrieval"] = "unavailable until project corpus is built"
                    report["survives_missing_index"] = True
            else:
                status = tool_json(await session.call_tool("zotero_status", {}))
                report["connected"] = status["connected"]
                report["zotero_version"] = status["zoteroVersion"]
                result = tool_json(
                    await session.call_tool(
                        "zotero_search_items",
                        {
                            "q": "pilot_fes_toolchain_validation_no_matching_source",
                            "limit": 1,
                        },
                    )
                )
                report["retrieval"] = "read-only search succeeded"
                report["retrieval_count"] = len(result["items"])
            return report


def validate_retrieval():
    """Exercise real embeddings, LanceDB and MCP on disposable authored text."""
    prepare_engine()
    import chunk_embed
    import numpy as np
    import query
    import store
    import torch

    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    model = query.get_model()
    chunk_embed._MODEL = model
    text = "Project tooling validation uses a disposable literature retrieval fixture."
    vectors = model.encode([text], normalize_embeddings=True, convert_to_numpy=True)
    assert np.isfinite(vectors).all()
    report = {
        "model": query.EMBED_MODEL,
        "dimension": int(vectors.shape[1]),
        "mps_available": torch.backends.mps.is_available(),
        "device": str(model.device),
        "offline_embedding": "passed",
    }
    with tempfile.TemporaryDirectory(prefix="pilot-fes-rag-") as directory:
        os.environ["SCHOLAR_RAG_DIR"] = directory
        with store.connect() as connection:
            store.upsert_document(
                connection,
                {
                    "doc_id": "toolchain-fixture",
                    "title": "Toolchain validation fixture",
                    "source": "folder",
                    "authors": ["Fixture, Tooling"],
                    "year": 2026,
                },
            )
        _, table = chunk_embed.open_table(vectors.shape[1])
        table.add(
            [
                {
                    "chunk_id": "toolchain-fixture:0",
                    "doc_id": "toolchain-fixture",
                    "ord": 0,
                    "section": "methods",
                    "page_start": 1,
                    "page_end": 1,
                    "title": "Toolchain validation fixture",
                    "authors": "Fixture, Tooling",
                    "year": 2026,
                    "journal": "",
                    "doi": "",
                    "text": text,
                    "vector": vectors[0].tolist(),
                }
            ]
        )
        table.create_fts_index("text", replace=True)
        hits = query.search("disposable literature retrieval fixture", k=1, hybrid=True)
        assert hits[0]["doc_id"] == "toolchain-fixture"
        assert hits[0]["pages"] == [1, 1]
        # Exercise the original MCP server against the same disposable store.
        parameters = StdioServerParameters(
            command=sys.executable,
            args=[
                str(skill_root() / ".claude/skills/scholar-rag/assets/mcp_server.py")
            ],
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )

        async def fixture_mcp():
            async with stdio_client(parameters) as streams:
                async with ClientSession(*streams) as session:
                    await session.initialize()
                    response = tool_json(
                        await session.call_tool(
                            "rag_search",
                            {
                                "query": "disposable literature retrieval fixture",
                                "k": 1,
                            },
                        )
                    )
                    assert response["results"][0]["doc_id"] == "toolchain-fixture"
                    document = tool_json(
                        await session.call_tool(
                            "rag_get_document",
                            {
                                "doc_id": "toolchain-fixture",
                            },
                        )
                    )
                    assert document["doc_id"] == "toolchain-fixture"

        asyncio.run(fixture_mcp())
        report["hybrid_search"] = "passed"
        report["mcp_retrieval"] = "passed on disposable authored fixture"
    os.environ["SCHOLAR_RAG_DIR"] = str(ROOT / ".scholar-rag")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-model", action="store_true")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if args.with_model:
        # Set the policy before embedding dependencies cache environment settings.
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["TRANSFORMERS_OFFLINE"] = "1"
    report = {
        "checked_at": datetime.now(UTC).isoformat(),
        "python": sys.version.split()[0],
    }
    assert sys.version_info[:2] == (3, 12)
    subprocess.run([sys.executable, "-m", "pip", "--no-cache-dir", "check"], check=True)
    packages = {
        "numpy": "numpy",
        "pandas": "pandas",
        "scipy": "scipy",
        "statsmodels": "statsmodels",
        "scikit-learn": "sklearn",
        "matplotlib": "matplotlib",
        "seaborn": "seaborn",
        "plotnine": "plotnine",
        "pyarrow": "pyarrow",
        "pyreadstat": "pyreadstat",
        "openpyxl": "openpyxl",
        "jupyterlab": "jupyterlab",
        "ipykernel": "ipykernel",
        "linearmodels": "linearmodels",
        "tqdm": "tqdm",
        "requests": "requests",
        "beautifulsoup4": "bs4",
        "lxml": "lxml",
        "great_tables": "great_tables",
        "ruff": "ruff",
        "black": "black",
        "mypy": "mypy",
        "pytest": "pytest",
        "pymupdf": "fitz",
        "lancedb": "lancedb",
        "sentence-transformers": "sentence_transformers",
        "mcp": "mcp",
        "networkx": "networkx",
        "igraph": "igraph",
        "leidenalg": "leidenalg",
    }
    report["packages"] = {}
    for distribution, module in packages.items():
        importlib.import_module(module)
        report["packages"][distribution] = importlib.metadata.version(distribution)
    report["scholar_skill_count"] = len(
        list((Path.home() / ".codex/skills").glob("scholar-*/SKILL.md"))
    )
    assert report["scholar_skill_count"] >= 35
    skill_root()
    servers = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]
    codex = tomllib.loads((ROOT / ".codex/config.toml").read_text())["mcp_servers"]
    report["mcp"] = {}
    for name, entry in servers.items():
        assert entry["command"] == codex[name]["command"]
        assert entry["args"] == codex[name]["args"]
        assert Path(entry["command"]).is_file()
        report["mcp"][name] = asyncio.run(validate_mcp(name, entry))
    if args.with_model:
        report["retrieval_fixture"] = validate_retrieval()
    output = json.dumps(report, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output)
    print(output)


if __name__ == "__main__":
    main()
