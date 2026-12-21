import argparse
import asyncio
import json
import os
import sys
import logging
from pathlib import Path
from typing import List, Dict

import tomli

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("pr_review")

# Setup for standalone testing or integration
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from services.agents import get_client


def load_global_config() -> dict:
    """Standalone provider config (mirrors app.py load_global_config)."""
    config_path = Path(__file__).with_name("config.toml")
    if config_path.exists():
        with open(config_path, "rb") as f:
            return tomli.load(f)
    return {}


def load_standalone_specs() -> dict:
    """Standalone agent specs (mirrors data/simulator_state.json).

    app.py get_agent_specs() is Chainlit-session-bound and unusable here,
    and services/agents.py defines no get_agent_specs, so read the
    persistent roster directly.
    """
    state_path = Path(__file__).parent / "data" / "simulator_state.json"
    if not state_path.exists():
        state_path = Path("data/simulator_state.json")
    if state_path.exists():
        try:
            with open(state_path, encoding="utf-8") as f:
                state = json.load(f)
            specs = state.get("agent_specs", {})
            if specs:
                return specs
        except (OSError, ValueError) as e:
            logger.warning(f"Could not load {state_path}: {e}")
    # Minimal fallback so the scaffold stays importable/runnable offline.
    return {
        "Default": {
            "model": "openrouter/auto",
            "bio": "Standalone PR review fallback agent.",
        }
    }


from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_agentchat.teams import SelectorGroupChat
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from simulator_tools import TOOL_CATALOG, fetch_github_pr

# Canonical PR-diff tool lives in simulator_tools (real httpx .diff fetch);
# this scaffold uses that shared implementation so Tech_Lead reviews real diffs.

async def review_pr(pr_url: str):
    logger.info(f"Starting PR review for {pr_url}")

    specs = load_standalone_specs()
    # Standalone roster has no "enabled" flag; treat every entry as available.
    enabled_specs = list(specs.items())

    if not enabled_specs:
        logger.error("No models found in data/simulator_state.json")
        return

    # Use the first available model for all roles for simplicity in this scaffold
    base_name, base_spec = enabled_specs[0]
    model_name = base_spec.get("model", "openrouter/auto")
    global_config = load_global_config()
    if base_spec.get("base_url"):
        global_config = {
            **global_config,
            "provider": {
                **global_config.get("provider", {}),
                "base_url": base_spec["base_url"],
            },
        }
    logger.info(f"Using model {model_name} from spec '{base_name}'")
    client = get_client(model_name, global_config)

    # Define personas
    personas = {
        "Code_Critic": "You are a harsh but fair code critic. You look for inefficiencies, code smells, and poor naming conventions.",
        "Security_Auditor": "You are a paranoid security auditor. You look for vulnerabilities, injection flaws, and insecure dependencies.",
        "QA_Engineer": "You are a meticulous QA engineer. You look for missing tests, edge cases, and logic bugs.",
        "Tech_Lead": "You are the pragmatic Tech Lead. You guide the discussion, summarize the findings, and make the final decision to approve or reject. End your summary with 'CONSENSUS_REACHED'."
    }

    agents = []
    for name, system_message in personas.items():
        agent = AssistantAgent(
            name=name,
            model_client=client,
            system_message=system_message,
            tools=[fetch_github_pr] if name == "Tech_Lead" else [] # Give Tech Lead the tool
        )
        agents.append(agent)

    text_termination = TextMentionTermination("CONSENSUS_REACHED")
    max_message_termination = MaxMessageTermination(max_messages=10)
    termination = text_termination | max_message_termination

    team = SelectorGroupChat(
        participants=agents,
        model_client=client,
        termination_condition=termination
    )

    prompt = f"Please review the pull request at {pr_url}. Tech_Lead, please fetch the PR diff and coordinate the review."

    logger.info("Swarm initialized. Starting discussion...")

    # Run the swarm
    async for event in team.run_stream(task=prompt):
        if hasattr(event, "source") and hasattr(event, "content"):
            logger.info(f"[{event.source}] {event.content}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GitHub PR Review Agents")
    parser.add_argument("url", type=str, help="GitHub PR URL")
    args = parser.parse_args()

    try:
        asyncio.run(review_pr(args.url))
    except KeyboardInterrupt:
        logger.info("Review cancelled.")
