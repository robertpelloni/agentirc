"""Offline unit tests for simulator_core pure helpers (no keys, no network)."""
import unittest

from simulator_core import (
    DEFAULT_MODE,
    MODERATOR_MODES,
    SCENARIO_PRESETS,
    display_agent_name,
    estimate_tokens,
    format_usd,
    make_default_automation,
    make_default_store,
    normalize_agent_token,
    sanitize_key,
)


class TestDisplayName(unittest.TestCase):
    def test_gpt5_underscore_maps_to_dash_name(self):
        self.assertEqual(display_agent_name("GPT_5"), "GPT-5")

    def test_other_underscores_become_dashes(self):
        self.assertEqual(display_agent_name("Code_Critic"), "Code-Critic")


class TestNormalizeHelpers(unittest.TestCase):
    def test_normalize_agent_token_strips_non_alnum(self):
        self.assertEqual(normalize_agent_token("GPT-5!"), "gpt5")

    def test_sanitize_key_lowercases_and_dashes(self):
        self.assertEqual(sanitize_key("  Hello World! "), "hello-world")


class TestFormatHelpers(unittest.TestCase):
    def test_format_usd_six_places(self):
        self.assertEqual(format_usd(1.5), "$1.500000")

    def test_estimate_tokens_empty_is_zero(self):
        self.assertEqual(estimate_tokens(""), 0)

    def test_estimate_tokens_minimum_one(self):
        self.assertEqual(estimate_tokens("hi"), 1)


class TestPresets(unittest.TestCase):
    def test_scenario_modes_valid(self):
        for name, preset in SCENARIO_PRESETS.items():
            self.assertIn(preset["mode"], ("broadcast", "discuss"), name)

    def test_moderator_modes_cover_expected_keys(self):
        for key in ("off", "facilitator", "strict", "critic", "chaos"):
            self.assertIn(key, MODERATOR_MODES)


class TestDefaultStores(unittest.TestCase):
    def test_make_default_store_has_agent_specs(self):
        store = make_default_store()
        self.assertIn("agent_specs", store)
        self.assertTrue(store["agent_specs"])

    def test_make_default_automation_disabled_by_default(self):
        auto = make_default_automation()
        self.assertFalse(auto["enabled"])

    def test_default_mode_is_broadcast(self):
        self.assertEqual(DEFAULT_MODE, "broadcast")


if __name__ == "__main__":
    unittest.main()
