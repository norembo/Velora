#!/usr/bin/env python3
"""Run VELORA REST and WebSocket transports in one shared application process."""
import asyncio
import ipaddress
import os
import threading

from websockets.asyncio.server import serve

from rest import VAPApplication, create_server
from websocket import websocket_handler


def _is_public(host):
    try:
        return not ipaddress.ip_address(host).is_loopback
    except ValueError:
        return host != "localhost"


async def run():
    rest_host = os.getenv("VELORA_HOST", "127.0.0.1")
    rest_port = int(os.getenv("VELORA_PORT", "8787"))
    ws_host = os.getenv("VELORA_WS_HOST", rest_host)
    ws_port = int(os.getenv("VELORA_WS_PORT", "8788"))
    db_path = os.getenv("VELORA_DB_PATH", "data/velora.sqlite3")
    require_signatures = os.getenv("VELORA_REQUIRE_SIGNATURES", "0") == "1"

    if (_is_public(rest_host) or _is_public(ws_host)):
        if not require_signatures:
            raise SystemExit("Refusing public bind: VELORA_REQUIRE_SIGNATURES=1 required")
        if not os.getenv("VELORA_ENROLLMENT_TOKEN"):
            raise SystemExit("Refusing public bind: VELORA_ENROLLMENT_TOKEN required")
        if db_path == ":memory:":
            raise SystemExit("Refusing public bind: persistent VELORA_DB_PATH required")
        if os.getenv("VELORA_PUBLIC_TLS_TERMINATED") != "1":
            raise SystemExit("Refusing public bind: trusted TLS reverse proxy required")

    app = VAPApplication(require_signatures=require_signatures, db_path=db_path)
    httpd = create_server(rest_host, rest_port, app)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        async with serve(lambda ws: websocket_handler(ws, app), ws_host, ws_port,
                         max_size=1_048_576, ping_interval=20, ping_timeout=20):
            print(f"VELORA REST listening on http://{rest_host}:{rest_port}")
            print(f"VELORA WebSocket listening on ws://{ws_host}:{ws_port}/v1/ws")
            print("REST and WebSocket share one VAPApplication and live message bus.")
            await asyncio.Future()
    finally:
        httpd.shutdown()
        httpd.server_close()
        thread.join(timeout=5)
        app.close()


if __name__ == "__main__":
    try:
        asyncio.run(run())
    except KeyboardInterrupt:
        pass
