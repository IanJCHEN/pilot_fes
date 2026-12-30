# Repository Guidelines

## Project Structure

This repository is the `pilot_fes` research workspace. Tooling lives in `scripts/`, with Python regression tests in `tests/`. Python 3.12 dependencies are pinned in `requirements.txt` and installed in `.venv/`. The Node.js 22+ Zotero MCP runtime is pinned in `package.json` and `package-lock.json`. MCP registrations live in `.mcp.json` and `.codex/config.toml`. Setup evidence lives in `output/tooling-setup/`. The project literature store is `.scholar-rag/`. Manuscript, research data, included-source corpus, and figure style locations await project-specific definition.

## Build, Test, and Development

Follow `README.md` for environment recreation. Run canonical commands from the repository root.

```bash
.venv/bin/python scripts/configure_tooling.py
.venv/bin/python -m pip check
.venv/bin/python scripts/validate_toolchain.py --with-model --report output/tooling-setup/validation.json
.venv/bin/python scripts/scholar_rag.py status
.venv/bin/jupyter lab
```

The configuration generator writes machine-local executable paths for reliable client startup. Regenerate registrations after moving the workspace or changing Node installations. The Python launcher derives data paths from its project location. Native PyTorch execution and the local Zotero HTTP API can require execution outside an agent's restricted sandbox.

## Coding Style

Keep configuration files valid, minimal, and consistently formatted. Use descriptive file and directory names. Python formatting and lint rules are configured in `pyproject.toml`. Run `.venv/bin/black scripts tests` and `.venv/bin/ruff check scripts tests`.

## Testing Guidelines

Run the full regression suite with `.venv/bin/pytest -q`. Name Python test files `test_*.py` under `tests/`. The MCP smoke test uses read-only Zotero calls and disposable authored retrieval text. It saves aggregate validation results. Project corpus retrieval becomes available after its sources have been selected and indexed.

## Commits and Pull Requests

There is no commit history from which to infer a message convention. Use concise, imperative commit subjects that describe one change, such as `Add MCP configuration validation`. Pull requests should explain the change, list validation performed, and link related issues when applicable. Include screenshots only for changes with a visual interface.

## Security and Configuration

Keep `.mcp.json` limited to server launch configuration. Do not commit credentials, tokens, or machine-specific secrets. Review dependency and command changes before adding or updating MCP server entries.

## Research Sources and MCP Scope

`scholar-rag` exposes `rag_search`, `rag_get_document`, `rag_neighbors`, and `rag_stats` for this repository's `.scholar-rag/` store. The launcher pins the store to this workspace and opens the existing SQLite manifest read-only when serving. Corpus construction runs through explicit CLI commands. Report corpus status and retrieval errors accurately. A tool failure establishes service unavailability.

`zotero-native-mcp` connects to the running Zotero application's local API. It exposes reading and writing capabilities. Define the included-source boundary through a selected collection or PDF folder before indexing. Library visibility establishes access. Inclusion follows the project's source-selection decision. Set `SCHOLAR_ZOTERO_DIR` from Zotero's actual data-directory preference before Zotero ingestion.

Additional background or guideline corpora require their own defined source boundaries and local stores. The setup guide's LR_WF corpus names and library identifiers describe that project's environment.

The 35 Open Scholar skills currently resolve through the host's global installation. `scripts/scholar_rag.py` locates the engine under `~/.codex/open-scholar-skill`. Set `SCHOLAR_SKILL_ROOT` for another checkout location. Read the relevant installed `SKILL.md` before applying a skill. The serving launcher enables offline flags after locating a local model snapshot. The smoke test checks actual model loading. Graph extraction and summarization additionally require an available local Ollama model.

## Writing, Citations, and Figures

Use the current project manuscript and designated style references when provided. Preserve its developing structure and source-level accuracy, including mixed and null findings. Mark unresolved source support `[CITATION NEEDED]`. Verify author, year, source identity, passage, and page against project-included sources and retain provenance. Before finalizing scholarly prose, run the installed `scripts/gates/verify-citations.sh` against the draft and resolve its findings through library records and source documents. The gate performs heuristic checks. Source-level verification completes the citation review.

Preserve prior manuscript versions and use explicit, reviewable edits. Save revised drafts with a new version identifier. Follow the plotting theme and style reference specified for the project when preparing figures.

## Data Handling and Reproducibility

Apply the selected scholar skill's data-handling gates to actual input assets. Inspect `.claude/safety-status.json` when it exists. Inputs marked `NEEDS_REVIEW` or `HALTED` follow the installed safety workflow before ingestion. Determine safety status from this project's assets and provenance. Keep local input data, credentials, and retrieved full text out of committed tooling logs.

Keep skill-step action and observation summaries in append-only traces under the chosen output root's `logs/`. Use the installed `emit-trace.sh` and render with `render-trace.sh`. Record aggregate metrics, verdicts, and file references. Use concise decision summaries in the trace's reasoning field. Archive scripts executed against research data under the output root with date, skill, purpose, and input/output references, preserving earlier script versions. Verify generated outputs exist and inspect their contents before reporting completion.
