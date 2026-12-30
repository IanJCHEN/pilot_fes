# pilot_fes research tooling

The toolchain follows `agent_tooling_setup_guide.md` with a project-local Python 3.12 environment, a pinned Zotero MCP runtime, and an isolated literature-store path. Its baseline is macOS Apple Silicon with Node.js 22 or newer.

## Install and reconnect

The current workspace has its dependencies installed. Recreate them on another machine with the following commands from the repository root.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
npm ci --ignore-scripts
.venv/bin/python scripts/configure_tooling.py
.venv/bin/python -m pip check
```

Python dependencies have exact versions in `requirements.txt`. The package lock pins `zotero-native-mcp` 1.0.2 and its dependency tree. A shared `.venv` contains the guide's numerical, statistical, plotting, data-I/O, notebook, developer, retrieval, and graph packages.

The installed Open Scholar Skill checkout is located through `~/.codex/open-scholar-skill`. Set `SCHOLAR_SKILL_ROOT` to another checkout path when needed. The verified checkout revision is `a4e26ae50b2114ef6f3236c35e54dbcca3ad428f`. The 35 global scholar skill links and their targets were verified on this host. Each external integration has its own runtime prerequisites.

Regenerate MCP registrations after moving the workspace or changing the Node installation. This creates machine-local executable paths in `.mcp.json` and `.codex/config.toml`. The Python launcher derives the literature-store path from its own location. Codex reads the project TOML. Claude Code enables the two project MCP registrations through `.claude/settings.local.json`. Restart or reconnect the client to discover the tools.

## Validate

```bash
.venv/bin/python scripts/validate_toolchain.py --with-model --report output/tooling-setup/validation.json
.venv/bin/pytest -q
.venv/bin/ruff check scripts tests
.venv/bin/black --check scripts tests
.venv/bin/python scripts/scholar_rag.py status
```

The complete smoke test imports all direct Python dependencies, checks both MCP handshakes, calls Zotero status and a read-only search, checks the project corpus path, and exercises real embedding plus hybrid retrieval on disposable authored text. It requires the running Zotero local API and a cached `BAAI/bge-m3` model. On this host, restricted agent sandboxing blocks the local HTTP API and aborts PyTorch's native runtime. Run the smoke test in a normal terminal or through approved execution outside that sandbox.

The cached model passed local-only loading and embedding with dimension 1024. MPS acceleration is available. The launcher enables offline flags after finding a local snapshot. The smoke test verifies actual model loading, which also checks that the cached snapshot is usable.

## Use the tools

`zotero-native-mcp` exposes 28 library tools through the running local Zotero application. Zotero 10.0.11 status and read-only search passed. Its local API communication setting must be enabled. Write operations follow Zotero's own authorization flow.

`scholar-rag` exposes `rag_stats`, `rag_search`, `rag_get_document`, and `rag_neighbors`. Its store is fixed to this workspace's `.scholar-rag/`. Optional symbolic graph seeds resolve to the project's `.scholar-knowledge/`. Serving opens the existing SQLite manifest read-only. The launcher returns a recoverable tool error when the project vector index is unavailable.

The project source corpus awaits a collection or PDF-folder selection. Its current status is `corpus-missing`. After choosing the included PDF folder, run the explicit construction stages with its actual path.

```bash
.venv/bin/python scripts/scholar_rag.py ingest folder /absolute/path/to/included-pdfs
.venv/bin/python scripts/scholar_rag.py extract run
.venv/bin/python scripts/scholar_rag.py chunk_embed run --batch 48
.venv/bin/python scripts/scholar_rag.py status
.venv/bin/python scripts/scholar_rag.py query 'your research question' --hybrid --json
```

For Zotero ingestion, first verify its configured data directory, set `SCHOLAR_ZOTERO_DIR`, and select the project's source boundary. Use the installed `scholar-rag` instructions for collection-specific preparation. GraphRAG extraction and summaries additionally require a running local Ollama model. Graph dependencies are installed. Graph inference awaits the project corpus and model selection.

Background and guideline retrieval servers can be added when their project-specific corpora are defined. This setup registers the existing Zotero source and the project literature store.

Start the notebook interface with `.venv/bin/jupyter lab`. The environment includes `ipykernel` for the project Python kernel.

## Setup record

Validation results are in `output/tooling-setup/validation.json`, with skill traces and their rendered process log under `output/tooling-setup/logs/`. `AGENTS.md` records the project's citation, source-scope, versioning, logging, and data-handling workflow.

The npm audit reports two high-severity findings through the Zotero package's Zod 3 dependency, with `fixAvailable` reported as false. Details are retained in `output/tooling-setup/npm-audit.json`. The affected dependency is constrained by the upstream server's declared dependency range. This remains an outstanding dependency issue.
