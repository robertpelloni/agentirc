# Roadmap

## Short Term
- [x] Refine external bridge payloads (MCP compliance).
- [x] Enhance UI feedback for tool calls in the retro aesthetic.

## Medium Term
- [x] Full multi-room real-time websocket bridging UI.
- [x] Support for local LLMs via Ollama natively in the UI config.

## Long Term
- [x] A fully headless mode driven entirely by IRC clients.
- [x] Advanced agent autonomous scheduling with persistent memory.

- [x] Improved UI latency via async tool I/O.

- [x] Implemented Admin Tool Management UI.

- [x] Comprehensive tests for vision processing.

- [x] Native MCP server support.

## Maintenance (Dec 2026, unreleased, version held at 0.45.3)
- [x] No-shell hardening: `/judge` + bridge-agent `TypeError` fixes, builder ownership split (`app.py` vs `services/agents.py`), `pr_review_agents.py` scaffold repair, import-safe `discord_bridge.py`, `HEADLESS.md`/`DEPLOY.md` corrections.
- [x] Restored `tests/` as an offline suite (unrun — shell down); gate is `python -m unittest discover tests` per `DEVOPS.md`.
- [x] Persona prompt dedupe in `app.py::create_team` to canonical wording (unrun — shell down; verified by re-read).
- [x] Fixed `/remove-model` to persistent roster symmetric with `/add-model` (unrun — shell down; verified by re-read).
- [x] Added canonical `fetch_github_pr` to `simulator_tools.TOOL_CATALOG` so the `pr_review` scenario resolves (unrun — shell down; verified by re-read).
- [x] Unified `pr_review_agents.py` scaffold to the canonical `fetch_github_pr` import; mock removed (unrun — shell down; verified by re-read + search).
- [x] Wired `headless_irc.py handle_privmsg` to `inbox/` JSON persistence (unrun — shell down; verified by re-read).
- [x] Tier-1 help/dead-code pass (Dec 21, unrun — shell down; verified by re-read): `/me`, `/slap`, `/bridge-websocket` added to `/help`; unreachable `/topic` tail + shadowed second `/slap` removed; `HEADLESS.md` inbox-wired note corrected.
- [x] P1 `/poll` implemented (Dec 21, unrun — shell down; verified by re-read + search): `parse_poll_args` + `build_poll_text` + `build_poll_prompt` in `simulator_core.py`, `/poll` route + `/me` `return True` fix in `app.py`; live round-trip + edge cases still need shell test.
- [x] Test-gate hang fixed (Dec 21, shell restored): `apply_add_model` → `simulator_core.py`, `listen_to_websocket` → `websocket_bridge_runtime.py`; `discover` **verified** `Ran 51 tests OK`; pure `/poll` edges verified live against real code (empty/1-option → usage, 11 options → cap, unterminated quote → parse error, blank question → empty error, valid → parsed). Chainlit `:8888` boot verified 200 with refactored `app.py`.
- [ ] P1-verify (needs Robert approval + LLM keys): live `/poll` vote fan-out round-trip through running Chainlit; pure-function edges **verified live** Dec 22 + gate re-verified `Ran 51 tests OK`; do not delete from help per parity rule.
- [ ] Parked (needs shell/git + Robert): F-1 builder deletion (`app.py` locals vs `services/agents.py` — ownership documented, no deletion without runtime test); `CHANGELOG.md` 0.46.0 heading vs `VERSION.md` 0.45.3 reconcile; MEMORY dup keep-which.
- [ ] P2 dead-code (Dec 22, needs shell test before deleting): duplicate bridge-policy quartet — `app.py:1118-1148` handles first and returns, so the identical `app.py:1555-1585` block is unreachable; behavior correct today, remove second block only after runtime test. Re-verified Dec 22 file-only: same `handle_command` at `:852`, no `command =` reassignment, first block returns True on all paths.
