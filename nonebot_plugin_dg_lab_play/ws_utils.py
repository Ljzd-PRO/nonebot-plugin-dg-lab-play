from __future__ import annotations

from typing import Optional
from urllib.parse import urlparse


def websocket_origin(uri: str) -> Optional[str]:
    """Build an HTTP(S) Origin header value from a WebSocket URI."""
    parsed = urlparse(uri)
    if parsed.scheme not in {"ws", "wss"} or not parsed.netloc:
        return None
    http_scheme = "https" if parsed.scheme == "wss" else "http"
    return f"{http_scheme}://{parsed.netloc}"
