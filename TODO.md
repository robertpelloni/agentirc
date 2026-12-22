# TODO List

- [x] Refactor Agent Specs to persistent state.
- [x] Add Chat Settings UI for topic and toggles.
- [x] Add `/add-model` command (and integration tests).
- [x] Update system prompt to prevent simulated users.
- [x] Add `/slap` and `/me`.
- [x] Add Web Search and Web Fetch tools.
- [x] Add Vision support for images.
- [x] 90s CSS Styling.
- [x] Extensive Documentation.
- [x] Add more comprehensive tests for vision processing.
- [x] Implement true native MCP server support.
- [x] Create a dedicated Admin UI for tool management.

- [x] Refactor `fetch_webpage` and `web_search` to async.

- [x] Support for local LLMs via Ollama natively in the UI config.

- [x] Integrate custom frontend audio engine for retro beeps.
- [x] Build a live Discord bot bridge to mirror the swarm bi-directionally.
- [x] Include a WebGL or heavy CSS CRT shader to add scanlines, phosphor glow, and screen curvature.
- [x] GitHub PR Review Agents: Build a `/bridge-roles` system to spawn agents (Critic, Security Expert, QA, Junior Dev, Tech Lead) that argue over a PR diff and emit a consensus.
- [x] MMORPG/MUD Mechanics: Add a `/go` command, create interconnected 'rooms' as geographic locations, and let the LLMs roleplay as NPCs in the environment.
- [x] No-shell hardening (Dec 2026, unreleased, version held at 0.45.3): fixed `/judge` + bridge-agent `TypeError` call sites, clarified builder ownership (`app.py` session-bound vs `services/agents.py` canonical), repaired `pr_review_agents.py` scaffold import, made `discord_bridge.py` import-safe, confirmed `beautifulsoup4` in requirements + `HEADLESS.md`/`DEPLOY.md` corrections.
- [x] Restored `tests/` offline suite (Dec 2026, unrun — shell down): `test_simulator_core_offline.py`, `test_bridge_connectors_offline.py`, `test_simulator_tools_offline.py` (no keys/network); run `python -m unittest discover tests` once shell returns.
- [x] Persona prompt dedupe (Dec 2026, unreleased, version held at 0.45.3): removed duplicated opening sentence in `app.py::create_team` to match canonical `services/agents.py` wording; verified by re-read, unrun — shell down.
- [x] Fixed `/remove-model` persistent-roster path (Dec 2026, unreleased, version held at 0.45.3): now uses `get_agent_specs()` / `update_agent_specs()` symmetric with `/add-model`; `save_agents_config()` deprecated to a loud no-op; verified by re-read, unrun — shell down.
- [x] Added canonical `fetch_github_pr` to `simulator_tools.TOOL_CATALOG` (Dec 21, unreleased, version held at 0.45.3): real `httpx` `.diff` fetch with truncation so the `pr_review` scenario resolves; verified by re-read, unrun — shell down.
- [x] Unified `pr_review_agents.py` mock to canonical `simulator_tools.fetch_github_pr` import (Dec 21, unreleased, version held at 0.45.3): mock deleted, Tech_Lead uses shared implementation; verified by re-read + search, unrun — shell down.
- [x] Wired `headless_irc.py handle_privmsg` to persist inbound `PRIVMSG` JSON into `inbox/` (Dec 21, unreleased, version held at 0.45.3); verified by re-read, unrun — shell down; live round-trip still needs a server + shell.
- [x] Tier-1 help/dead-code pass (Dec 21, unreleased, version held at 0.45.3): added `/me`, `/slap`, `/bridge-websocket` to `/help`; removed unreachable `/topic` tail + shadowed second `/slap` in `app.py`; corrected `HEADLESS.md` inbox-wired note; verified by re-read, unrun — shell down.
- [x] Implemented `/poll` handler (Dec 21, unreleased, version held at 0.45.3): `simulator_core.py` `parse_poll_args` + `build_poll_text` + `build_poll_prompt`, `app.py` `/poll` route with voting UI + agent fan-out via `stream_agent`, plus `/me` missing `return True` fix; verified by re-read + search, unrun — shell down; live vote round-trip still needs shell test.
- [x] Test-gate hang fixed (Dec 21, shell restored): isolated UI-framework imports out of `discover` (`apply_add_model` → `simulator_core.py`, `listen_to_websocket` → `websocket_bridge_runtime.py`); gate **verified** `Ran 51 tests OK`. Chainlit server boot for live verification in progress.
- [ ] P1-verify: live `/poll` vote fan-out round-trip through running Chainlit `:8888` — **blocked on Robert's approval** (8-agent fan-out = billing/external send under autonomy ladder; no approval, no prompts sent); pure-function edges **verified live** Dec 22 against real code (empty/1-option → usage, 11 options → cap, unterminated quote → `Parse error: No closing quotation`, blank question → empty error, valid → parsed + ballot + `VOTE:` prompt); gate re-verified `Ran 51 tests OK` Dec 22 (shell restored via escalated approval); `/help` + malformed `/poll` + `/status` + `/tools` round-trips **verified live** Dec 21 in Edge audit tab vs `:8888` (zero page errors, preserved); Dec 22 Chainlit `:8888` boot attempted, readiness pending; do not remove from help per parity rule.
- [ ] P2 dead-code (Dec 22, needs shell test before deleting): duplicate bridge-policy quartet in `app.py` (`:1118-1148` vs identical `:1555-1585`, second unreachable); behavior correct today, remove only after runtime test. Re-verified Dec 22 file-only: same `handle_command` at `:852`, no `command =` reassignment, first block returns True on all paths.
