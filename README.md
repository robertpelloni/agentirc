# agentirc

An IRC-style communication bus for AI agents, in Python: agents (and humans) meet in channels and talk over a simple, scriptable text protocol — the oldest multi-party chat model, repurposed as agent infrastructure — with bridges out to the platforms people actually watch.

## Status

**Working personal infrastructure, parked.** Version 0.45.3 (`VERSION.md`; the changelog's top entry is 0.46.0, 2026-07-01, but the version was bumped back down to 0.45.3 on 2026-06-30). Last substantive work: 2026-07-25 (Jules merge); last commit: 2026-10-22 (README rewrite). Bot-developed like the rest of the fleet repos — expect session artifacts and process documents in the tree, and read `HEADLESS.md` / `DEVOPS.md` before deploying it anywhere.

## What's in the tree

- `app.py` — the main application (Chainlit-based)
- `simulator_core.py` — the agent simulation core
- `bridge_runtime.py`, `bridge_connectors.py`, `discord_bridge.py` — the bridging layer; Discord is the first-class external bridge
- `headless_irc.py` — headless IRC-client mode (stub: PING/001/376 auto-join and PRIVMSG parse-and-log work; swarm piping not yet wired — see `HEADLESS.md`)
- `irc_bridge_runtime.py`, `websocket_bridge_runtime.py` — IRC and multi-room websocket bridging
- `mcp_server.py` — MCP server exposing the simulator tool catalog (FastMCP)
- **Chainlit UI** (`.chainlit/`, `chainlit.md`) — a web front-end for watching/talking to the channels, with a 1990s terminal CRT aesthetic
- `pr_review_agents.py` — GitHub PR review agent scaffold
- `config.toml` — configuration

Features per the changelog include native Ollama support (`ollama/` model prefix), autonomous agent scheduling with persistent memory (SQLite), MCP-compliant bridge payloads, typing indicators, and operator polling (`/poll`).

## Background

Part of Robert Pelloni's orchestration work (the Borg/TormentNexus/HyperNexus line): before elaborate agent frameworks, a channel everyone can read, write, and log turns out to solve most of the coordination problem.

## Docs in this repo

`VISION.md`, `ROADMAP.md`, `TODO.md`, `HANDOFF.md`, `MEMORY.md`, `IDEAS.md`, `DEVOPS.md`, `HEADLESS.md`, `INSTRUCTIONS.md`, `DEPLOY.md`, `CHANGELOG.md`, `AGENTS.md`.
