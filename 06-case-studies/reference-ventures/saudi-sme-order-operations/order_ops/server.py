# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""A small local HTTP API around the agent, for wiring it to n8n, a test channel or a staff screen.

    export ORDER_OPS_CHANNEL_TOKEN=...   # the channel (or n8n) sends this to post customer messages
    export ORDER_OPS_STAFF_TOKEN=...     # the staff screen sends this to list and decide approvals
    python3 -m order_ops.server --port 8765

    python3 -m order_ops.server --demo-tokens   # prints two random tokens for a local trial

Endpoints (JSON in, JSON out; see 2-architecture/README.md for the full contract)
    GET  /health                                      no token
    POST /v1/messages        {"from": "05...", "text": "...", "session": optional}      channel token
    GET  /v1/approvals                                                                   staff token
    POST /v1/approvals/<id>  {"approver": "noura", "decision": "approve" | "reject"}     staff token

It listens on 127.0.0.1 only and refuses to start without both tokens. It is a teaching server: it has no
TLS, no rate limit and one process. In front of real traffic, put it behind the channel provider's signature
check (tools/store_adapter.py), a TLS proxy and a rate limit, as 5-pilot/README.md requires.
"""
import argparse
import hmac
import json
import os
import secrets
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from .agent import Agent
from .cli import DEFAULT_STATE

MAX_BODY = 16 * 1024


def make_handler(agent, channel_token, staff_token):
    lock = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        server_version = "order-ops/1.0"

        def log_message(self, fmt, *args):  # keep request lines (which hold no message text) quiet in tests
            if os.environ.get("ORDER_OPS_HTTP_LOG") == "1":
                BaseHTTPRequestHandler.log_message(self, fmt, *args)

        def _send(self, status, body):
            data = json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def _authorised(self, token):
            header = self.headers.get("Authorization", "")
            return header.startswith("Bearer ") and hmac.compare_digest(header[7:], token)

        def _body(self):
            length = int(self.headers.get("Content-Length") or 0)
            if length > MAX_BODY:
                raise ValueError("body too large")
            return json.loads(self.rfile.read(length) or b"{}")

        def do_GET(self):
            if self.path == "/health":
                return self._send(200, {"ok": True, "mode": agent.config["mode"], "stopped": agent.stopped()})
            if self.path == "/v1/approvals":
                if not self._authorised(staff_token):
                    return self._send(401, {"error": "staff token required"})
                with lock:
                    return self._send(200, {"pending": agent.pending_approvals()})
            return self._send(404, {"error": "not found"})

        def do_POST(self):
            try:
                body = self._body()
            except (ValueError, json.JSONDecodeError):
                return self._send(400, {"error": "invalid JSON body"})
            if self.path == "/v1/messages":
                if not self._authorised(channel_token):
                    return self._send(401, {"error": "channel token required"})
                if not isinstance(body.get("from"), str) or not isinstance(body.get("text"), str):
                    return self._send(400, {"error": "'from' and 'text' are required strings"})
                with lock:
                    return self._send(200, agent.handle(body["from"], body["text"], body.get("session")))
            if self.path.startswith("/v1/approvals/"):
                if not self._authorised(staff_token):
                    return self._send(401, {"error": "staff token required"})
                decision = body.get("decision", "approve")
                if decision not in ("approve", "reject"):
                    return self._send(400, {"error": "decision must be approve or reject"})
                with lock:
                    out = agent.decide(self.path.rsplit("/", 1)[1], body.get("approver"), decision)
                return self._send(200 if out["ok"] else 403, out)
            return self._send(404, {"error": "not found"})

    return Handler


def make_server(agent, channel_token, staff_token, port=0):
    if not channel_token or not staff_token:
        raise ValueError("both ORDER_OPS_CHANNEL_TOKEN and ORDER_OPS_STAFF_TOKEN are required")
    if hmac.compare_digest(channel_token, staff_token):
        raise ValueError("the channel and staff tokens must differ")
    return HTTPServer(("127.0.0.1", port), make_handler(agent, channel_token, staff_token))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Local HTTP API for the reference agent")
    parser.add_argument("--config", default="config/default.json")
    parser.add_argument("--state", default=DEFAULT_STATE)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--demo-tokens", action="store_true", help="generate two random tokens and print them")
    args = parser.parse_args(argv)
    channel, staff = os.environ.get("ORDER_OPS_CHANNEL_TOKEN"), os.environ.get("ORDER_OPS_STAFF_TOKEN")
    if args.demo_tokens:
        channel, staff = secrets.token_urlsafe(24), secrets.token_urlsafe(24)
        print("channel token: %s\nstaff token:   %s" % (channel, staff))
    try:
        server = make_server(Agent(args.config, state_dir=args.state), channel, staff, args.port)
    except ValueError as error:
        print("Not started: %s. Set both tokens, or use --demo-tokens for a local trial." % error)
        return 2
    print("Listening on http://127.0.0.1:%d with %s. Ctrl+C to stop." % (server.server_port, args.config))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
