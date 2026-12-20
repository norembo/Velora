"""VELORA Token Saver: lossless compact encoding and context references.

This module never changes a signed VAP envelope. Compact encoding is intended
for unsigned application payloads or for transport after the signature has been
verified and the original canonical envelope retained.
"""
from __future__ import annotations

import hashlib
import json
import zlib
from typing import Any, Dict, Optional

# Reversible key dictionary. Unknown keys are preserved verbatim.
_KEY_TO_SHORT = {
    "protocol": "p", "type": "t", "message_id": "mid", "from": "f",
    "to": "to", "timestamp": "ts", "nonce": "n", "body": "b",
    "task_id": "tid", "created_by": "cb", "capabilities": "cap",
    "priority": "pri", "description": "d", "input": "in", "output": "out",
    "status": "s", "result": "r", "context_id": "cid", "context_hash": "ch",
}
_SHORT_TO_KEY = {v: k for k, v in _KEY_TO_SHORT.items()}
_FORMAT_KEY = "_velora_compact"


def _map(value: Any, mapping: Dict[str, str], *, decoding: bool = False) -> Any:
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if decoding:
                # A leading '~' escapes literal keys that would otherwise be
                # mistaken for compact aliases (and keys beginning with '~').
                if key.startswith("~"):
                    mapped_key = key[1:]
                else:
                    mapped_key = mapping.get(key, key)
            else:
                if key in mapping:
                    mapped_key = mapping[key]
                elif key in _SHORT_TO_KEY or key.startswith("~"):
                    mapped_key = "~" + key
                else:
                    mapped_key = key
            if mapped_key in result:
                raise ValueError("compact key collision")
            result[mapped_key] = _map(item, mapping, decoding=decoding)
        return result
    if isinstance(value, list):
        return [_map(v, mapping, decoding=decoding) for v in value]
    return value

def canonical_json(value: Any) -> bytes:
    """Stable UTF-8 JSON representation suitable for hashing and caching."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def encode_compact(value: Dict[str, Any]) -> bytes:
    """Encode a JSON object losslessly using reversible short field names."""
    if not isinstance(value, dict):
        raise TypeError("VELORA compact payload must be a JSON object")
    compact = _map(value, _KEY_TO_SHORT)
    wrapped = {_FORMAT_KEY: 1, "v": compact}
    return canonical_json(wrapped)


def decode_compact(data: bytes | str) -> Dict[str, Any]:
    """Decode compact data; reject unknown format versions."""
    if isinstance(data, bytes):
        data = data.decode("utf-8")
    wrapped = json.loads(data)
    if not isinstance(wrapped, dict) or wrapped.get(_FORMAT_KEY) != 1:
        raise ValueError("unsupported VELORA compact format")
    value = _map(wrapped.get("v"), _SHORT_TO_KEY, decoding=True)
    if not isinstance(value, dict):
        raise ValueError("invalid compact payload")
    return value


def content_hash(value: Any) -> str:
    return hashlib.sha256(canonical_json(value)).hexdigest()


class ContextStore:
    """Small in-memory content-addressed context cache; caller owns persistence."""
    def __init__(self) -> None:
        self._items: Dict[str, Any] = {}

    def put(self, value: Any) -> Dict[str, str]:
        digest = content_hash(value)
        self._items[digest] = value
        return {"context_id": digest[:24], "context_hash": digest}

    def get(self, context_hash: str) -> Any:
        if context_hash not in self._items:
            raise KeyError("context not found; send full context")
        value = self._items[context_hash]
        if content_hash(value) != context_hash:
            raise ValueError("context integrity check failed")
        return value


def encode_transport(data: bytes, level: int = 6) -> bytes:
    """zlib transport compression; reduces bytes, not necessarily LLM tokens."""
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    return zlib.compress(data, level)


def decode_transport(data: bytes) -> bytes:
    return zlib.decompress(data)


def token_count(text: str, encoding: str = "cl100k_base") -> Optional[int]:
    """Return exact tiktoken count when installed, otherwise None."""
    try:
        import tiktoken  # optional dependency
    except ImportError:
        return None
    return len(tiktoken.get_encoding(encoding).encode(text))


def create_delta(previous: Dict[str, Any], current: Dict[str, Any]) -> Dict[str, Any]:
    """Create a deterministic top-level delta tied to the exact base content hash."""
    if not isinstance(previous, dict) or not isinstance(current, dict):
        raise TypeError("delta inputs must be JSON objects")
    changed = {k: current[k] for k in sorted(current)
               if k not in previous or previous[k] != current[k]}
    removed = sorted(k for k in previous if k not in current)
    return {"delta_version": 1, "base_hash": content_hash(previous),
            "set": changed, "delete": removed}


def apply_delta(previous: Dict[str, Any], delta: Dict[str, Any]) -> Dict[str, Any]:
    """Apply a delta only when its base hash matches; otherwise require full state."""
    if delta.get("delta_version") != 1:
        raise ValueError("unsupported delta version")
    if content_hash(previous) != delta.get("base_hash"):
        raise ValueError("delta base mismatch; request full state")
    if not isinstance(delta.get("set"), dict) or not isinstance(delta.get("delete"), list):
        raise ValueError("invalid delta")
    result = dict(previous)
    for key in delta["delete"]:
        if not isinstance(key, str):
            raise ValueError("invalid delta delete key")
        result.pop(key, None)
    result.update(delta["set"])
    return result


def batch_messages(messages: list[Dict[str, Any]], max_items: int = 100) -> list[list[Dict[str, Any]]]:
    """Split messages into bounded batches without dropping or reordering items."""
    if max_items < 1:
        raise ValueError("max_items must be positive")
    if any(not isinstance(item, dict) for item in messages):
        raise TypeError("each batched message must be a JSON object")
    return [messages[i:i + max_items] for i in range(0, len(messages), max_items)]


SUPPORTED_ENCODINGS = ("json", "velora-compact-v1")


def negotiate_encoding(local_capabilities: list[str], peer_capabilities: list[str]) -> str:
    """Choose a mutually supported payload encoding; safely fall back to JSON."""
    if not isinstance(local_capabilities, list) or not isinstance(peer_capabilities, list):
        raise TypeError("capabilities must be lists")
    common = set(local_capabilities).intersection(peer_capabilities)
    return "velora-compact-v1" if "velora-compact-v1" in common else "json"


def encode_for_peer(payload: Dict[str, Any], peer_capabilities: list[str],
                    min_savings_bytes: int = 8) -> Dict[str, Any]:
    """Encode an unsigned application payload only when peer support and size win.

    The returned encoding label is transport metadata. Never pass a signed VAP
    envelope here: callers must preserve signatures over the original envelope.
    """
    if not isinstance(payload, dict):
        raise TypeError("payload must be a JSON object")
    if min_savings_bytes < 0:
        raise ValueError("min_savings_bytes cannot be negative")
    standard = canonical_json(payload)
    if "velora-compact-v1" not in peer_capabilities:
        return {"encoding": "json", "data": standard}
    compact = encode_compact(payload)
    if len(standard) - len(compact) < min_savings_bytes:
        return {"encoding": "json", "data": standard}
    return {"encoding": "velora-compact-v1", "data": compact}


def decode_from_transport(encoding: str, data: bytes | str) -> Dict[str, Any]:
    """Decode a payload using its negotiated transport encoding."""
    if encoding == "json":
        if isinstance(data, bytes):
            data = data.decode("utf-8")
        value = json.loads(data)
        if not isinstance(value, dict):
            raise ValueError("JSON payload must be an object")
        return value
    if encoding == "velora-compact-v1":
        return decode_compact(data)
    raise ValueError("unsupported payload encoding")
