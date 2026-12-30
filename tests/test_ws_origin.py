import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "ws_utils",
    ROOT / "nonebot_plugin_dg_lab_play" / "ws_utils.py",
)
assert SPEC is not None and SPEC.loader is not None
_ws_utils = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(_ws_utils)
websocket_origin = _ws_utils.websocket_origin


class TestWebsocketOrigin(unittest.TestCase):
    def test_wss_domain_origin(self):
        self.assertEqual(
            websocket_origin("wss://example.com/path"), "https://example.com"
        )

    def test_ws_domain_with_port(self):
        self.assertEqual(
            websocket_origin("ws://example.com:5678"), "http://example.com:5678"
        )

    def test_ip_also_gets_origin(self):
        self.assertEqual(
            websocket_origin("ws://127.0.0.1:5678"), "http://127.0.0.1:5678"
        )

    def test_invalid_returns_none(self):
        self.assertIsNone(websocket_origin("not-a-uri"))


if __name__ == "__main__":
    unittest.main()
