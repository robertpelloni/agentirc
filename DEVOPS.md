# DevOps & Deployment

## Environment Setup
- Python 3.14+ recommended.
- Install dependencies: `pip install -r requirements.txt`.
- Copy `.env.example` to `.env` and fill `OPENROUTER_API_KEY`.

## Running the App
- Canonical: run `python run.py` to start the web interface (verified in `run.py`: forces `chainlit run app.py --port 8888`).
- Direct alternative: `chainlit run app.py -w` also starts the UI (dev watch mode); use the canonical command when port 8888 matters.

## Tests
- Offline `unittest`-style suite, all verified 2026-12-16 by direct read (run UNVERIFIED — shell down): `tests/test_add_model.py` (`TestAddModelCommand` vs `app.handle_command`, `/add-model` usage-string assertion), `tests/test_pure_helpers.py` (104-line `simulator_core` + `bridge_connectors` helper suite), `tests/test_simulator_core_offline.py` (pure `simulator_core` helpers), `tests/test_bridge_connectors_offline.py` (catalog + deliver/route, no network), `tests/test_simulator_tools_offline.py` (calculator/memory/catalog, no network). Full `tests/` listing is still UNVERIFIED — shell is down so no directory listing, and file search has returned empty for known-present files before; do not treat absence from search as proof of absence.
- Live smoke check: `python -m unittest test_mcp_server.py` (asserts FastMCP server name `AgentIRC`).
- `python -m unittest discover tests` (per AGENTS.md rule 2) is unrunnable here until shell returns to confirm the suite and run it. Note (2026-12-14, shell down; re-verified 2026-12-16): the gate only collects `unittest`-style files (the five above). `tests/test_bridge_websocket.py` and `tests/test_vision.py` are pytest-style (`import pytest`, `@pytest.mark.asyncio`) — run those with `python -m pytest tests/test_bridge_websocket.py tests/test_vision.py`. `Pillow` (runtime import at `simulator_core.py:2136`), `pytest`, and `pytest-asyncio` are now declared in `requirements.txt`; installed versions UNVERIFIED without shell.

## State Management
- `simulator_state.json` persists lineups, personas, jobs, and agent configurations. Ensure this file is backed up.
