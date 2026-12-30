"""2026-12-30. Expand Zotero title/abstract coverage and resolve new attachments.

Inputs prior MCP search checkpoint. Updates search-results.json and attachments.json.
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


async def main():
    target = OUT / "search-results.json"
    data = json.loads(target.read_text())
    entry = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]["zotero-native-mcp"]
    parameters = StdioServerParameters(command=entry["command"], args=entry["args"], cwd=ROOT)
    async with stdio_client(parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            for q in ("thermal", "microclimate", "microclimatic", "heat perception", "heat comfort", "human comfort", "bioclimatic", "questionnaire"):
                rows = []
                start = 0
                while True:
                    response = tool_json(await session.call_tool("zotero_search_items", {"q": q, "start": start, "limit": 100, "verbose": True}))
                    batch = response["items"]
                    rows.extend(batch)
                    if not response.get("hasMore"):
                        break
                    start = response["nextStart"]
                data["queries"][q] = [r["key"] for r in rows]
                data["items"].update({r["key"]: r for r in rows})
                print("EXPANSION", q, len(rows), "UNIQUE", len(data["items"]), flush=True)
            target.write_text(json.dumps(data, ensure_ascii=False, indent=2))
            path = OUT / "attachments.json"
            resolved = json.loads(path.read_text())
            newkeys = set(data["items"]) - set(resolved)
            for i,key in enumerate(sorted(newkeys)):
                try:
                    result = tool_json(await session.call_tool("zotero_get_attachment_path", {"itemKey": key}))
                except Exception as error:
                    result = {"error": str(error)}
                resolved[key] = result
                path.write_text(json.dumps(resolved, indent=2))
                if i % 25 == 0:
                    print("RESOLVING", i, "OF", len(newkeys), flush=True)
            print("RESOLVED", len(resolved))


asyncio.run(main())
