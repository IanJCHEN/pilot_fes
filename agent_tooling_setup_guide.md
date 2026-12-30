# Agent Tooling Setup Guide

This document records the reusable agent-tooling pattern observed in the LR_WF project. It is intended as a technical starting point for a separate project. Replace project paths, corpus names, safety scope, and citation rules with the destination project's actual requirements.

## Status and scope

- Observed on 2026-12-30 in the LR_WF project on macOS ARM64.
- The active project interpreter is `.venv/bin/python`, running CPython 3.12.13. Its `pyvenv.cfg` says `include-system-site-packages = false` and identifies a `uv`-managed base Python.
- The active `.venv` has no `pip` module. Its package inventory could not be obtained with `python -m pip list`, so package installation/availability in that environment remains unverified.
- `.mcp.json` contains three RAG servers. `.codex/config.toml` contains those servers and Zotero. MCP paths in the current files are absolute and must be regenerated for a different project or machine.
- Scholar skills are installed globally under `~/.codex/skills/` as symlinks into `~/.codex/open-scholar-skill/.claude/skills/`. This setup is host-specific and is not contained in the project repository.
- LR_WF's `.claude/settings.local.json` enables the three project RAG entries from `.mcp.json`. Its safety-status file records existing project assets. Treat the values as project-specific and do not copy them into another project.

## Python environment

### Recommended project layout

Use a project-local virtual environment and point every project-owned MCP command at the environment that contains that server's dependencies.

```text
other-project/
├── .venv/                 # shared project Python environment, if appropriate
├── .venv-specialized/     # optional isolated environment for a server with conflicting/heavy dependencies
├── requirements.txt
├── .mcp.json
└── .codex/config.toml
```

For a portable environment, create it on the target machine. Do not copy an existing virtual environment between machines or operating systems. Pin Python to a supported version and install through the target interpreter.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
```

On Windows, use the corresponding `py -3.12 -m venv .venv` and `.venv\\Scripts\\python.exe` paths. `uv venv --python 3.12 .venv` is also suitable when `uv` is the chosen environment manager. Keep one authoritative dependency file and validate the actual interpreter with `python --version`, `python -m pip list`, and a server smoke test.

### Packages observed in this project

`requirements-social-science.txt` lists general analysis and authoring packages. These are declared requirements, not confirmed installed packages in the current `.venv`.

| Package | Declared use |
|---|---|
| `numpy`, `pandas`, `scipy`, `statsmodels`, `scikit-learn` | Numerical analysis and statistical modeling |
| `matplotlib`, `seaborn`, `plotnine` | Plotting |
| `pyarrow`, `pyreadstat`, `openpyxl` | Data and spreadsheet I/O |
| `jupyterlab`, `ipykernel` | Notebook workflows |
| `linearmodels` | Econometric panel/linear models |
| `tqdm`, `requests`, `beautifulsoup4`, `lxml` | Progress, HTTP, and HTML/XML processing |
| `great_tables` | Tables |
| `ruff`, `black`, `mypy`, `pytest` | Linting, formatting, typing, and tests |

The broadDesign RAG has a separate `scripts/broaddesign_rag/requirements.txt` with these declared constraints:

```text
lancedb==0.39.0
sentence-transformers==6.1.0
numpy>=2.2,<3
scikit-learn>=1.6,<2
mcp>=1.26,<3
igraph>=0.11,<2
leidenalg>=0.10,<1
```

For another project, install only dependencies for the servers and workflows it will use. Heavy embedding/vector dependencies can live in a dedicated environment. LR_WF's broadDesign setup creates `.venv-broaddesign` and does not install automatically unless explicitly run with `--install`. Its launcher selects that environment first, then the project `.venv`, then the launching interpreter.

## MCP registration

### Available project registrations

| MCP | Registration location | Current command and role |
|---|---|---|
| `scholar-rag` | `.mcp.json`, `.codex/config.toml` | Project `.venv` Python launching the installed Open Scholar Skill RAG server. Uses `.scholar-rag-full/`, the included-literature corpus. Offline Hugging Face/Transformers environment flags are set. |
| `broaddesign-rag` | `.mcp.json`, `.codex/config.toml` | Project Python launching `scripts/broaddesign_rag/launch.py`. Uses the isolated broadDesign store and a separate dependency file/environment. Read-only search and graph tools. |
| `guideline-rag` | `.mcp.json`, `.codex/config.toml` | Project Python launching `scripts/guideline_rag/server.py`. Uses the separate guideline store and offline model flags. Read-only retrieval and graph tools. |
| `zotero` | `.codex/config.toml` | `zotero-mcp serve`, configured with a library ID. The MCP client must be able to resolve the executable, and credentials/library access must be configured for the target user. |

The three LR_WF RAG database servers are listed here only to describe the registration pattern. Do not copy or attach those databases to another project. Create MCP entries only for that project's intended and authorized data sources. `.mcp.json` and Codex TOML are separate client configuration formats. Keep registrations consistent where both clients are used. Use project-relative launcher scripts to derive data paths from `__file__` or the project root rather than embedding the current user's absolute path.

The RAG servers use `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` where model artifacts are already local. This avoids runtime downloads. It requires the model files to exist in the expected cache or bundled path. MCP clients generally need a restart/reconnect after configuration changes before new tool namespaces appear.

Codex's observed MCP entries set startup/tool timeouts and per-tool `approval_mode = "approve"`. Revisit timeout and approval settings for each destination project and client. Do not assume that the same tool names or permissions are available until the server is running and the client has discovered it.

### Zotero status

Zotero is present in Codex configuration, not in the project's `.mcp.json`. The configuration includes search, item/collection metadata, PDF page/outline, semantic search, and bibliography-export tools. A registration alone does not verify the external Zotero service, library access, executable, or credentials. Validate those independently in the destination environment.

## Skills

### Installed scholar skill family

The host has these Open Scholar Skill modules installed as global symlinks:

`scholar-analyze`, `scholar-annotate`, `scholar-auto-improve`, `scholar-auto-research`, `scholar-brainstorm`, `scholar-causal`, `scholar-citation`, `scholar-code-review`, `scholar-collaborate`, `scholar-compute`, `scholar-conceptual`, `scholar-data`, `scholar-design`, `scholar-eda`, `scholar-ethics`, `scholar-hypothesis`, `scholar-idea`, `scholar-init`, `scholar-journal`, `scholar-knowledge`, `scholar-ling`, `scholar-lit-review`, `scholar-lit-review-hypothesis`, `scholar-monitor`, `scholar-open`, `scholar-openai`, `scholar-polish`, `scholar-qual`, `scholar-rag`, `scholar-replication`, `scholar-respond`, `scholar-safety`, `scholar-simulate`, `scholar-verify`, and `scholar-write`.

These are modules in a researcher-in-the-loop suite. They are invoked individually and share project rules through `AGENTS.md`/`CLAUDE.md`; availability of a symlink does not establish that every external integration or API used by a skill is configured. The global skill installation and its targets must be installed on the new host. Avoid copying symlinks whose target paths point back to this machine.

Codex also exposes system skills such as `imagegen`, `openai-docs`, and `skill-creator` in its managed skill directory. Availability depends on the agent host and session, so list and verify tools/skills in the target environment rather than treating these as project dependencies.

## Writing and research output requirements

The following requirements are the LR_WF project's current template. Adapt them explicitly for the destination project.

- Use the destination project's current manuscript as context and preserve its developing structure. Use designated reference papers for word choice and sentence organization, applying patterns to new synthesis without copying wording.
- Maintain source-level accuracy. Represent null, mixed, and contradictory findings plainly, and do not inflate significance or evidentiary strength.
- Cite only sources in the destination project's defined included-literature scope. Do not invent references. Mark unverified claims as `[CITATION NEEDED]` until checked. A previous project's bibliography or citations do not establish provenance for the new project.
- Before finalizing scholarly prose, run the installed citation-verification gate against the draft when applicable. Verify source details through the project's configured library/retrieval tools and preserve citation provenance.
- Avoid broad regex replacements or destructive in-place editing on manuscript files because citation markers, provenance, and structural anchors may be damaged. Use explicit, reviewable edits.
- Do not overwrite manuscript drafts. Check versioning rules and save a new version. Preserve prior versions.
- When producing figures, follow the project's declared plotting theme and style source. Do not introduce an unapproved default theme.
- The local RAG stores have distinct source scope. In the template project, broadDesign is background-only and guideline records are supplemental. Search results and graph links are retrieval aids. Similarity/co-occurrence is not a citation, causal claim, or verified synthesis.
- For translated documents without aligned page markers, do not infer page-level citations from translation position. Preserve the source document identifier and report page unavailable.

### Objectivity and factual reporting

Use direct, evidence-based wording. Identify methodological limitations at their specific location. Distinguish observed configuration from a functioning service. Do not report a package, tool, citation, path, test, or output as available or verified until checked.

### Reproducibility and traceability

The current project-wide scholar rules require a trace record for each skill step, rendered process logs from the trace, and archival of scripts executed against project data. Logs should contain reasoning/action/observation summaries, aggregate metrics, verdicts, and file references. Do not put raw data rows, respondent values, or PII in traces. Script archives include a date, skill, purpose, and input/output paths, and existing scripts are not overwritten. Follow the installed skill's exact gates and output-root conventions in the destination project.

## Project instruction file pattern

Create an `AGENTS.md` for the new project with:

1. Project identity and current manuscript/data locations.
2. Explicit included-source scope and boundaries for background or supplementary corpora.
3. Output style and structure references.
4. Citation-verification procedure and treatment of unresolved claims.
5. Data-handling rules and safety-status workflow appropriate to that project's data.
6. Versioning, script archival, trace logging, and output verification steps.
7. MCP names, source boundaries, limitations, and local/offline behavior.

Keep project-specific requirements outside any auto-managed skill block. Do not copy LR_WF's existing safety-status records, source scopes, absolute paths, library identifier, or literature claims into another project.

## Setup validation checklist

- Confirm the target Python version and create the environment on the target machine.
- Install declared packages with that environment's interpreter and run `python -m pip check`.
- Confirm each MCP command points to an existing interpreter and server script.
- Start/reconnect the MCP client and verify each intended server's tools appear.
- Run one harmless stats/status call and one retrieval call against the intended target-project data.
- Verify read-only servers open the intended store and have no path to unrelated stores.
- Verify model availability before setting offline environment flags.
- Confirm Zotero or other external services separately from static config.
- Read the destination project's own skill instructions and adapt its citation, safety, versioning, and trace gates.
- Check that generated outputs exist and inspect their contents before reporting completion.
