"""Offline unit tests for bridge_connectors (no network calls)."""
import tempfile
import unittest
from pathlib import Path

from bridge_connectors import (
    CONNECTOR_CATALOG,
    build_connector_catalog_text,
    build_connector_payload_message,
    deliver_to_console,
    deliver_to_inbox,
    deliver_to_jsonl,
    deliver_to_discord,
    deliver_to_mcp,
    deliver_to_webhook,
    route_payload,
)


class TestCatalog(unittest.TestCase):
    def test_catalog_has_six_connectors(self):
        self.assertEqual(
            set(CONNECTOR_CATALOG.keys()),
            {"console", "inbox", "jsonl", "webhook", "mcp", "discord"},
        )

    def test_catalog_text_lists_every_connector(self):
        text = build_connector_catalog_text()
        for name in CONNECTOR_CATALOG:
            self.assertIn(name, text)


class TestPayloadMessages(unittest.TestCase):
    def test_room_snapshot_message(self):
        msg = build_connector_payload_message(
            {"kind": "room_snapshot", "room": "lobby", "topic": "t",
             "entries": [{"author": "a", "content": "hi"}]}
        )
        self.assertIn("lobby", msg)

    def test_bridge_note_message(self):
        msg = build_connector_payload_message(
            {"kind": "bridge_note", "source_room": "a", "target_room": "b"}
        )
        self.assertIn("a", msg)
        self.assertIn("b", msg)


class TestDeliverValidation(unittest.TestCase):
    def test_webhook_requires_endpoint(self):
        with self.assertRaises(ValueError):
            deliver_to_webhook({"kind": "x"}, None)

    def test_mcp_requires_endpoint(self):
        with self.assertRaises(ValueError):
            deliver_to_mcp({"kind": "x"}, None)

    def test_discord_requires_endpoint(self):
        with self.assertRaises(ValueError):
            deliver_to_discord({"kind": "x"}, None)

    def test_console_returns_message(self):
        result = deliver_to_console({"kind": "x"})
        self.assertEqual(result["connector"], "console")
        self.assertTrue(result["message"])

    def test_route_unknown_raises(self):
        with self.assertRaises(ValueError):
            route_payload({"kind": "x"}, "nope")

    def test_route_console(self):
        result = route_payload({"kind": "x"}, "console")
        self.assertEqual(result["connector"], "console")


class TestFileConnectors(unittest.TestCase):
    def test_inbox_writes_json_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = deliver_to_inbox({"kind": "chat", "content": "hi"},
                                      inbox_dir=Path(tmp))
            self.assertEqual(result["connector"], "inbox")
            self.assertTrue(Path(result["destination"]).exists())

    def test_jsonl_appends_one_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out.jsonl"
            result = deliver_to_jsonl({"kind": "chat"}, output_path=out)
            self.assertEqual(result["connector"], "jsonl")
            self.assertEqual(len(out.read_text(encoding="utf-8").strip().splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
