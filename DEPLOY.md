# Deployment Instructions

1. Ensure Python 3.14.3 is installed.
2. Clone repository.
3. Install requirements using `pip install -r requirements.txt`.
4. Configure the API endpoint in `config.toml`. Manage the model roster via the Chainlit UI / `/add-model` (persisted in `data/simulator_state.json`). Note: `agents_config.json` was removed in 0.39.0 — `load_agents_config()` in `app.py` is now a stub returning `{}`.
5. Run using `python run.py`.

## Environment Variables
- `OPENROUTER_API_KEY`: Required if using OpenRouter models.
- `CHAINLIT_AUTH_SECRET`: Not currently required — auth is disabled in `app.py` ("Auth disabled — no login required") and no `password_auth_callback` exists in the tree. Only set this if you re-enable Chainlit authentication.
- `AGENTIRC_USER_<USERNAME>`: Legacy / unused while auth is disabled. No `AGENTIRC_USER_*` handling exists in the tree.

## Versioning
The single source of truth for the project version is `VERSION.md`. The current version is `0.45.3`.
Note (2026-12-14, shell down so no git history to confirm): the `CHANGELOG.md` top entry is `0.46.0` and the `0.46.0 Updates` section below describes features already landed in the tree, but `VERSION`/`VERSION.md` still read `0.45.3`. Do not treat this box as 0.46.0 until the version is bumped per AGENTS.md rule 3 once shell/git is back to confirm HEAD.


### Version 0.32.0 Updates
Ensure `httpx` is installed and up-to-date for async tool I/O execution. Run `pip install -r requirements.txt`.
### Version 0.35.0 Updates
- Introduced a native MCP Server via `mcp.server.fastmcp`. Ensure the `mcp` package is installed (`pip install mcp`). To launch, run `python mcp_server.py`.
### Version 0.36.0 Updates
- Introduced native local LLM support via Ollama. Ensure Ollama is running locally on port 11434 if you append models prefixed with `ollama/`.
### Version 0.37.0 Updates
- Integrated a custom frontend audio engine in `public/irc.js`. No new backend dependencies required.
### Version 0.41.0 Updates
- Added `mcp` connector adapter. External systems can now consume outbound JSON-RPC payloads via `--connector mcp --endpoint <URL>`.
### Version 0.46.0 Updates
- Added `discord_bridge.py`. Requires `pip install discord.py` and `DISCORD_TOKEN` environment variable to run.
- Added `pr_review_agents.py` scaffold for autonomous GitHub PR reviews.
- Added `/bridge-websocket <ws_uri>` command to spawn background listeners for remote payload execution.
- Added `/go <room>` command for MUD mode NPC roleplay.
- Added frontend CRT shader via CSS for authentic 90s aesthetic.
