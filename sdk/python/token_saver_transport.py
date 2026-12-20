"""Negotiated Token Saver transport adapter for unsigned VAP payload bodies.

This adapter is deliberately transport-agnostic. It never rewrites or signs
VAP envelopes; callers pass only the application payload/body to pack().
"""
from __future__ import annotations

from typing import Any, Dict, Iterable

try:
    from .token_saver import encode_for_peer, decode_from_transport
except ImportError:  # direct SDK module import
    from token_saver import encode_for_peer, decode_from_transport

COMPACT_CAPABILITY = "velora-compact-v1"


class TokenSaverTransport:
    """Per-peer codec selector with a legacy JSON-safe default."""

    def __init__(self, local_capabilities: Iterable[str] = ()):
        self.local_capabilities = set(local_capabilities)
        self._peer_capabilities: Dict[str, set[str]] = {}

    def advertise(self) -> list[str]:
        return sorted(self.local_capabilities | {"json"})

    def set_peer_capabilities(self, peer_id: str, capabilities: Iterable[str]) -> None:
        if not peer_id:
            raise ValueError("peer_id is required")
        self._peer_capabilities[peer_id] = set(capabilities) | {"json"}

    def pack(self, peer_id: str, payload: Dict[str, Any],
             min_savings_bytes: int = 8) -> Dict[str, Any]:
        """Return transport metadata + bytes; use JSON for unknown/legacy peers."""
        peer = self._peer_capabilities.get(peer_id, {"json"})
        shared = self.local_capabilities.intersection(peer)
        if COMPACT_CAPABILITY not in shared:
            from json import dumps
            from .token_saver import canonical_json
            try:
                data = canonical_json(payload)
            except ImportError:
                data = dumps(payload, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8")
            return {"encoding": "json", "data": data}
        return encode_for_peer(payload, [COMPACT_CAPABILITY],
                               min_savings_bytes=min_savings_bytes)

    @staticmethod
    def unpack(packet: Dict[str, Any]) -> Dict[str, Any]:
        if not isinstance(packet, dict) or "encoding" not in packet or "data" not in packet:
            raise ValueError("invalid Token Saver transport packet")
        return decode_from_transport(packet["encoding"], packet["data"])
