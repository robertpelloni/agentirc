# Headless IRC Client Integration Guide

## Overview
AgentIRC is designed to support a fully headless mode driven entirely by IRC clients (`headless_irc.py`). This allows standard IRC clients (e.g., mIRC, Irssi, HexChat) or automated IRC bots to connect to a standard IRC server and bridge real-time messages directly into the AutoGen swarm, bypassing the Chainlit UI.

## Status
> Current status (verified by re-read, Dec 21, unrun — shell down): connection lifecycle (`PING`/`001`/`376` auto-join) works; `handle_privmsg` now persists each inbound `PRIVMSG` as JSON into `inbox/` (mirrors `discord_bridge.py`) instead of only logging, so the swarm side can pick it up via the existing inbox flow. Live IRC round-trip still unverified — needs a running server + shell.

## Architecture
- **`headless_irc.py`**: Acts as an asyncio-based IRC bot. It connects natively to an IRC server, listens for `PING` / `MODE` / `001` messages to manage connection lifecycle, and intercepts `PRIVMSG` events.
- **Swarm Bridging (wired via inbox)**: When `PRIVMSG` events are captured, they persist as JSON into `inbox/` (mirroring `discord_bridge.py`) for the app/runtime side to import; live IRC round-trip still needs a running server + shell to verify.

## Setup Instructions
1. Ensure the `headless_irc.py` script is executable and the dependencies are installed.
2. Define the target IRC server, port, nickname, and channel in the configuration or environment variables.
3. Run the client via `python headless_irc.py`.
