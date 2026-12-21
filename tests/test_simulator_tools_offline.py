"""Offline unit tests for simulator_tools pure helpers (no network)."""
import unittest

from simulator_tools import (
    TOOL_CATALOG,
    calculator,
    get_current_time,
    get_tools_by_names,
    memory_read,
    memory_store,
)


class TestCalculator(unittest.TestCase):
    def test_simple_arithmetic(self):
        self.assertEqual(calculator("2 + 3 * 4"), "14")

    def test_invalid_characters_rejected(self):
        self.assertTrue(calculator("__import__('os')").startswith("Error"))


class TestMemory(unittest.TestCase):
    def test_store_then_read_roundtrip(self):
        memory_store("cycle-test-key", "hello")
        self.assertEqual(memory_read("cycle-test-key"), "hello")

    def test_missing_key_reports_error(self):
        self.assertTrue(memory_read("definitely-missing-key-xyz").startswith("Error"))


class TestCatalog(unittest.TestCase):
    def test_expected_tools_present(self):
        for name in ("calculator", "memory_store", "memory_read",
                      "get_current_time", "web_search", "fetch_webpage"):
            self.assertIn(name, TOOL_CATALOG)

    def test_get_tools_by_names_filters_unknown(self):
        tools = get_tools_by_names(["calculator", "nope-not-a-tool"])
        self.assertEqual(len(tools), 1)
        self.assertEqual(tools[0], TOOL_CATALOG["calculator"])

    def test_current_time_is_iso_string(self):
        value = get_current_time()
        self.assertIsInstance(value, str)
        self.assertIn("T", value)


if __name__ == "__main__":
    unittest.main()
