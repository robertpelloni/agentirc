import unittest

from simulator_core import apply_add_model


class TestAddModelCommand(unittest.TestCase):
    """`/add-model` roster logic via simulator_core.apply_add_model.

    Tests the pure orchestration helper (no Chainlit/app import) that the
    app.py `/add-model` route delegates to.
    """

    def test_add_model_insufficient_args(self):
        agent_specs = {}
        enabled_agents = []
        notice, applied = apply_add_model("TestBot", agent_specs, enabled_agents)
        self.assertFalse(applied)
        self.assertEqual(
            notice,
            'Usage: `/add-model <name> <provider> <model_id> ["persona override"]`',
        )
        self.assertEqual(agent_specs, {})
        self.assertEqual(enabled_agents, [])

    def test_add_model_parse_error(self):
        agent_specs = {}
        enabled_agents = []
        notice, applied = apply_add_model('TestBot "unterminated', agent_specs, enabled_agents)
        self.assertFalse(applied)
        self.assertTrue(notice.startswith("Parse error:"))
        self.assertEqual(agent_specs, {})
        self.assertEqual(enabled_agents, [])

    def test_add_model_success(self):
        agent_specs = {}
        enabled_agents = []
        notice, applied = apply_add_model(
            'TestBot openai gpt-4o "A test bot"', agent_specs, enabled_agents
        )
        self.assertTrue(applied)
        self.assertIn("TestBot", agent_specs)
        self.assertEqual(agent_specs["TestBot"]["model"], "openai/gpt-4o")
        self.assertEqual(agent_specs["TestBot"]["bio"], "A test bot")
        self.assertEqual(
            agent_specs["TestBot"]["pricing"],
            {"input_per_million": 0.0, "output_per_million": 0.0},
        )
        self.assertIn("TestBot", enabled_agents)
        self.assertEqual(
            notice,
            "Model **TestBot** added to catalog and enabled. "
            "Restart session if needed to fully map catalog changes.",
        )

    def test_add_model_default_bio(self):
        agent_specs = {}
        enabled_agents = []
        notice, applied = apply_add_model(
            "TestBot openai gpt-4o", agent_specs, enabled_agents
        )
        self.assertTrue(applied)
        self.assertEqual(
            agent_specs["TestBot"]["bio"],
            "A new model instantiated as TestBot.",
        )


if __name__ == '__main__':
    unittest.main()
