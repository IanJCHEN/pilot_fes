"""Regenerate MCP client registrations for the current project location."""

import json
import shutil
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    python = ROOT / ".venv/bin/python"
    node = shutil.which("node")
    zotero = ROOT / "node_modules/zotero-native-mcp/build/index.js"
    for path in (python, zotero, ROOT / "scripts/scholar_rag.py"):
        if not path.is_file():
            raise FileNotFoundError(
                f"Install project dependencies first. Missing {path}"
            )
    if node is None:
        raise RuntimeError("Node.js 22 or newer is required.")
    servers = {
        "zotero-native-mcp": {"command": node, "args": [str(zotero)]},
        "scholar-rag": {
            "command": str(python),
            "args": [str(ROOT / "scripts/scholar_rag.py"), "serve"],
        },
    }
    codex = ROOT / ".codex/config.toml"
    if codex.exists():
        existing = tomllib.loads(codex.read_text())
        if set(existing) - {"mcp_servers"} or set(
            existing.get("mcp_servers", {})
        ) - set(servers):
            raise RuntimeError(
                "Merge existing Codex custom settings before regenerating configuration."
            )
    project = json.loads((ROOT / ".mcp.json").read_text())
    project.setdefault("mcpServers", {}).update(servers)
    text = []
    for name, server in servers.items():
        text.extend(
            [
                f"[mcp_servers.{name}]",
                f"command = {json.dumps(server['command'])}",
                f"args = {json.dumps(server['args'])}",
                f"cwd = {json.dumps(str(ROOT))}",
                "startup_timeout_sec = 60",
                "tool_timeout_sec = 180",
                "",
            ]
        )
    toml = "\n".join(text)
    tomllib.loads(toml)
    codex.parent.mkdir(exist_ok=True)
    codex.write_text(toml)
    (ROOT / ".mcp.json").write_text(json.dumps(project, indent=2) + "\n")
    print("Configured .mcp.json and .codex/config.toml for", ROOT)


if __name__ == "__main__":
    main()
