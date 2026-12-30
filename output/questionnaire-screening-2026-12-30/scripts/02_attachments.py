"""Resolve candidate attachments through Zotero MCP with resumable checkpoints.

Date 2026-12-30. Input search-results.json. Output attachments.json and seed items.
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
    items = json.loads((OUT / "search-results.json").read_text())["items"]
    checkpoint = OUT / "attachments.json"
    resolved = json.loads(checkpoint.read_text()) if checkpoint.exists() else {}
    entry = json.loads((ROOT / ".mcp.json").read_text())["mcpServers"]["zotero-native-mcp"]
    parameters = StdioServerParameters(command=entry["command"], args=entry["args"], cwd=ROOT)
    async with stdio_client(parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            for name, key in [("seed-lau", "DLMGBCJP"), ("seed-ma", "XD6VK9K3")]:
                result = tool_json(await session.call_tool("zotero_get_item", {"itemKey": key, "includeChildren": True}))
                (OUT / f"{name}.json").write_text(json.dumps(result, indent=2))
            collection = tool_json(await session.call_tool("zotero_search_items", {"collectionKey": "CAHSIRNK", "limit": 100, "verbose": True}))
            (OUT / "existing-questionnaire-collection.json").write_text(json.dumps(collection, indent=2))
            for item in collection["items"]:
                items[item["key"]] = item
            gate = asyncio.Semaphore(4)

            async def resolve(key):
                if key in resolved:
                    return
                async with gate:
                    try:
                        result = tool_json(await session.call_tool("zotero_get_attachment_path", {"itemKey": key}))
                    except Exception as error:
                        result = {"error": str(error)}
                    resolved[key] = result
                    checkpoint.write_text(json.dumps(resolved, indent=2))
                    if len(resolved) % 25 == 0:
                        print("RESOLVED", len(resolved), "OF", len(items), flush=True)

            await asyncio.gather(*(resolve(key) for key in items))
            print("DONE", len(resolved), "ERRORS", sum("error" in v for v in resolved.values()), flush=True)


asyncio.run(main())
