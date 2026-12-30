"""Search Zotero metadata and collections for outdoor thermal comfort papers.

Date 2026-12-30. Input is the project's configured local Zotero MCP server.
Output is the adjacent search-results.json and collection inventory.
"""

import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_toolchain import tool_json

QUERIES = [
    "outdoor thermal", "thermal comfort", "thermal perception", "thermal sensation",
    "thermal adaptation", "thermal adaptive", "thermal acceptability", "thermal preference",
    "Lau Choi", "Ma Tian", "microclimate questionnaire", "outdoor comfort",
    "thermal environment", "thermal satisfaction", "thermal stress", "heat perception",
]


async def paged(session, tool, arguments, field):
    rows = []
    start = 0
    while True:
        result = tool_json(await session.call_tool(tool, {**arguments, "start": start, "limit": 100}))
        batch = result.get(field, [])
        rows.extend(batch)
        if len(batch) < 100:
            return rows
        start += len(batch)


async def main():
    entry = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]["zotero-native-mcp"]
    parameters = StdioServerParameters(command=entry["command"], args=entry["args"], cwd=ROOT)
    async with stdio_client(parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            collections = await paged(session, "zotero_list_collections", {}, "collections")
            (OUT / "collections.json").write_text(json.dumps(collections, indent=2))
            print("COLLECTIONS", json.dumps([
                c for c in collections if any(t in c.get("name", "").lower()
                for t in ("7_1", "thermal", "comfort", "question", "qs", "outdoor"))
            ]), flush=True)
            results = {}
            all_items = {}
            for query in QUERIES:
                rows = await paged(session, "zotero_search_items", {
                    "q": query, "verbose": True, "topLevelOnly": True,
                }, "items")
                results[query] = [r["key"] for r in rows]
                all_items.update({r["key"]: r for r in rows})
                print("QUERY", query, len(rows), flush=True)
            payload = {"queries": results, "items": all_items}
            (OUT / "search-results.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2))
            print("UNIQUE_ITEMS", len(all_items))
            for key, row in all_items.items():
                data = row.get("data", row)
                creators = data.get("creators", [])
                names = " ".join(c.get("lastName", c.get("name", "")) for c in creators)
                if "2021" in data.get("date", "") and (
                    "Lau" in names or ("Ma" in names.split() and "Tian" in names)
                ):
                    print("SEED", key, names, data.get("date"), data.get("title"))


asyncio.run(main())
