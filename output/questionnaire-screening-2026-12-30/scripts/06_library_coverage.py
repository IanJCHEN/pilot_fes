"""2026-12-30. Check library abstracts to catch relevant papers missed by title searches.

Input Zotero MCP metadata. Output library-coverage.json and updated search checkpoints.
"""
import asyncio
import json
import re
import sys
from pathlib import Path
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_toolchain import tool_json

async def main():
    entry = json.loads((ROOT / '.mcp.json').read_text())['mcpServers']['zotero-native-mcp']
    parameters = StdioServerParameters(command=entry['command'], args=entry['args'], cwd=ROOT)
    data = json.loads((OUT/'search-results.json').read_text())
    attachments = json.loads((OUT/'attachments.json').read_text())
    added = []
    async with stdio_client(parameters) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            start=0
            total=0
            while True:
                result=tool_json(await session.call_tool('zotero_search_items',{'verbose':True,'limit':100,'start':start}))
                for item in result['items']:
                    total+=1
                    d=item.get('data',item)
                    text=d.get('title','')+' '+d.get('abstractNote','')+' '+json.dumps(d.get('tags',[]))
                    if item['key'] not in data['items'] and re.search(r'thermal.{0,20}(?:comfort|perception|sensation)|(?:outdoor|park|pedestrian|urban space).{0,60}(?:comfort|thermal|heat stress)',text,re.I):
                        key=item['key']; data['items'][key]=item; added.append(key)
                if not result.get('hasMore'):break
                start=result['nextStart']
            (OUT/'search-results.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
            for key in added:
                try:
                    result=tool_json(await session.call_tool('zotero_get_attachment_path',{'itemKey':key}))
                except Exception as error:
                    result={'error':str(error)}
                attachments[key]=result
            (OUT/'attachments.json').write_text(json.dumps(attachments,indent=2))
            (OUT/'library-coverage.json').write_text(json.dumps({'library_records_scanned':total,'abstract_expansion_keys':added,'candidate_records':len(data['items'])},indent=2))
            print('LIBRARY_RECORDS',total,'ADDED',len(added),'CANDIDATES',len(data['items']))
            for key in added:print(key,data['items'][key]['data'].get('title'))

asyncio.run(main())
