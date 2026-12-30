"""2026-12-30. Read current Zotero collection membership through MCP.

Inputs project MCP configuration and extraction manifest. Outputs a read-only
membership snapshot and comparison receipt under QS_full/sources and logs.
"""

import asyncio
import json
from datetime import UTC, datetime
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "QS_full"


def tool_json(result):
    if result.isError:
        raise RuntimeError(" ".join(p.text for p in result.content if p.type == "text"))
    return json.loads(next(p.text for p in result.content if p.type == "text"))


async def main():
    config = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"][
        "zotero-native-mcp"
    ]
    parameters = StdioServerParameters(
        command=config["command"], args=config["args"], cwd=ROOT
    )
    async with stdio_client(parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            status = tool_json(await session.call_tool("zotero_status", {}))
            collection = tool_json(
                await session.call_tool(
                    "zotero_get_collection", {"collectionKey": "HD8X8FPZ"}
                )
            )["collection"]
            assert collection["name"] == "7_1_1_QS_ai"
            items = []
            start = 0
            while True:
                page = tool_json(
                    await session.call_tool(
                        "zotero_search_items",
                        {"collectionKey": "HD8X8FPZ", "start": start, "limit": 100},
                    )
                )
                items.extend(page["items"])
                if not page.get("hasMore"):
                    break
                start = page["nextStart"]
    expected = {
        p["paper_id"] for p in json.loads((OUT / "sources/manifest.json").read_text())
    }
    actual = {p["key"] for p in items}
    report = {
        "checked_at": datetime.now(UTC).isoformat(),
        "collection": collection["name"],
        "collection_key": "HD8X8FPZ",
        "connected": status["connected"],
        "expected_count": len(expected),
        "actual_count": len(actual),
        "missing": sorted(expected - actual),
        "additional": sorted(actual - expected),
        "exact_membership_match": actual == expected,
        "operations": "read-only MCP status, collection retrieval and paginated item search",
    }
    (OUT / "sources/collection-membership.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n"
    )
    (OUT / "logs/collection-verification.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    print(json.dumps(report))
    assert (
        actual == expected
    ), "Collection membership changed. Reconcile extraction scope before completion."


if __name__ == "__main__":
    asyncio.run(main())
