"""2026-12-30. Add verified questionnaire papers to the requested Zotero collection.

Input confirmed-matches.json. Uses authorized Zotero MCP membership operations.
Outputs before/after snapshots and a write receipt. Safe to retry after partial work.
"""
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
COLLECTION = 'HD8X8FPZ'
sys.path.insert(0, str(ROOT / 'scripts'))
from validate_toolchain import tool_json


async def collection_items(session):
    items = []
    start = 0
    while True:
        result = tool_json(await session.call_tool('zotero_search_items', {
            'collectionKey': COLLECTION, 'limit': 100, 'start': start,
        }))
        items.extend(result['items'])
        if not result.get('hasMore'):
            return items
        start = result['nextStart']


async def main():
    matches = json.loads((OUT / 'confirmed-matches.json').read_text())
    keys = [row['key'] for row in matches]
    assert len(keys) == len(set(keys))
    entry = json.loads((ROOT / '.mcp.json').read_text())['mcpServers']['zotero-native-mcp']
    params = StdioServerParameters(command=entry['command'], args=entry['args'], cwd=ROOT)
    receipt_path = OUT / 'collection-write-receipt.json'
    receipt = json.loads(receipt_path.read_text()) if receipt_path.exists() else {'operations': []}
    async with stdio_client(params) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            collection = tool_json(await session.call_tool('zotero_get_collection', {'collectionKey': COLLECTION}))['collection']
            assert collection['name'] == '7_1_1_QS_ai'
            before = await collection_items(session)
            before_path = OUT / 'target-collection-before.json'
            if not before_path.exists():
                before_path.write_text(json.dumps(before, ensure_ascii=False, indent=2))
            status = tool_json(await session.call_tool('zotero_status', {}))
            print('TARGET', collection['name'], 'BEFORE', len(before), 'WRITE_ACCESS', status['writeAccess'], flush=True)
            for start in range(0, len(keys), 50):
                result = tool_json(await session.call_tool('zotero_add_items_to_collection', {
                    'collectionKey': COLLECTION, 'itemKeys': keys[start:start+50],
                }))
                receipt['operations'].append(result)
                receipt_path.write_text(json.dumps(receipt, indent=2))
                print('BATCH', start//50+1, 'ADDED', len(result['added']), 'PRESENT', len(result['alreadyPresent']), flush=True)
            after = await collection_items(session)
            (OUT / 'target-collection-after.json').write_text(json.dumps(after, ensure_ascii=False, indent=2))
            present = {item['key'] for item in after}
            missing = set(keys) - present
            assert not missing, f'Items missing from target collection: {sorted(missing)}'
            old_items = json.loads((OUT / 'search-results.json').read_text())['items']
            for item in after:
                if item['key'] not in keys:
                    continue
                old_collections = set(old_items[item['key']]['data'].get('collections', []))
                assert old_collections.issubset(item.get('collections', [])), item['key']
            receipt.update({'collection_name': collection['name'], 'collection_key': COLLECTION,
                            'confirmed_matches': len(keys), 'verified_matches_present': len(set(keys) & present),
                            'final_collection_size': len(after), 'original_memberships_verified': True})
            receipt_path.write_text(json.dumps(receipt, indent=2))
            print('VERIFIED', json.dumps({k:v for k,v in receipt.items() if k != 'operations'}), flush=True)


asyncio.run(main())
