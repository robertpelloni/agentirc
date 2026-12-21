"""Offline unit tests for pure, deterministic helpers.

No network, no API keys, no Chainlit session needed — importable and
runnable via `python -m unittest discover tests` once shell works.
(Run status UNVERIFIED in no-shell cycles; verified by read-back only.)
"""
import unittest

from simulator_core import (
    MODERATOR_MODES,
    SCENARIO_PRESETS,
    display_agent_name,
    estimate_tokens,
    format_usd,
    normalize_agent_token,
    sanitize_key,
)
from bridge_connectors import (
    CONNECTOR_CATALOG,
    build_connector_payload_message,
)


class TestDisplayAgentName(unittest.TestCase):
    def test_gpt5_special_case(self):
        self.assertEqual(display_agent_name("GPT_5"), "GPT-5")

    def test_underscores_become_dashes(self):
        self.assertEqual(display_agent_name("foo_bar"), "foo-bar")

    def test_plain_name_unchanged(self):
        self.assertEqual(display_agent_name("Claude"), "Claude")


class TestNormalizeAgentToken(unittest.TestCase):
    def test_lowercases_and_strips_non_alnum(self):
        self.assertEqual(normalize_agent_token("Hello World!"), "helloworld")

    def test_dash_removed(self):
        self.assertEqual(normalize_agent_token("GPT-5"), "gpt5")


class TestSanitizeKey(unittest.TestCase):
    def test_spaces_become_dashes(self):
        self.assertEqual(sanitize_key(" Hello World! "), "hello-world")

    def test_slash_becomes_dash(self):
        self.assertEqual(sanitize_key("a/b"), "a-b")


class TestFormatUsd(unittest.TestCase):
    def test_six_decimals(self):
        self.assertEqual(format_usd(1.5), "$1.500000")


class TestEstimateTokens(unittest.TestCase):
    def test_empty_is_zero(self):
        self.assertEqual(estimate_tokens(""), 0)

    def test_four_chars_is_one(self):
        self.assertEqual(estimate_tokens("abcd"), 1)

    def test_eight_chars_is_two(self):
        self.assertEqual(estimate_tokens("abcdefgh"), 2)


class TestCatalogInvariants(unittest.TestCase):
    def test_moderator_modes(self):
        self.assertEqual(
            set(MODERATOR_MODES),
            {"off", "facilitator", "strict", "critic", "chaos"},
        )

    def test_scenario_presets_present(self):
        for name in ("omni", "debate", "incident", "redteam", "worldbuild",
                     "product", "council", "pr_review", "mud_exploration"):
            self.assertIn(name, SCENARIO_PRESETS)

    def test_connector_catalog(self):
        self.assertEqual(
            set(CONNECTOR_CATALOG),
            {"console", "inbox", "jsonl", "webhook", "mcp", "discord"},
        )


class TestConnectorPayloadMessage(unittest.TestCase):
    def test_room_snapshot(self):
        msg = build_connector_payload_message({
            "kind": "room_snapshot", "room": "lobby",
            "topic": "t", "entries": [1, 2],
        })
        self.assertIn("lobby", msg)
        self.assertIn("entries=2", msg)

    def test_bridge_note(self):
        msg = build_connector_payload_message({
            "kind": "bridge_note",
            "source_room": "a", "target_room": "b",
        })
        self.assertIn("a -> b", msg)


if __name__ == "__main__":
    unittest.main()
