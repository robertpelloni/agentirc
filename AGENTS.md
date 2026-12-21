<!-- [HYPERNEXUS_AUTO_INJECTED] -->
> [!IMPORTANT]
> You are running within the HyperNexus environment. You MUST use your available tools frequently and proactively for researching, editing, executing, and validating your work. Always prioritize tool execution.

<!-- [TORMENTNEXUS_AUTO_INJECTED] -->
> [!IMPORTANT]
> You are running within the TormentNexus environment. You MUST use your available tools frequently and proactively for researching, editing, executing, and validating your work. Always prioritize tool execution.

# Universal Agent Instructions
1. **Never break the 90s aesthetic**: Any new UI elements must use the classes and styles defined in `public/irc.css` (behavior in `public/irc.js`). Note (2026-12-14): `public/style.css` does not exist in the tree; corrected from a stale path.
2. **Keep Core Logic Isolated**: Do not put complex business logic in `app.py`. Put it in `simulator_core.py` and test it in `tests/`.
3. **Always Update Docs**: Every feature must be documented in `CHANGELOG.md`, `ROADMAP.md`, `TODO.md`, and the version bumped in `VERSION.md`.
4. **Agent Integrity**: Do not prompt the agents to roleplay as fake users; they must roleplay as themselves (the model).
