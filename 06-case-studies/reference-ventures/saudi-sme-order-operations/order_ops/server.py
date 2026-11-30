# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""A small local HTTP API around the agent, for wiring it to n8n, a test channel or a staff screen.

    export ORDER_OPS_CHANNEL_TOKEN=...                 # the channel (or n8n) sends this to post customer messages
    export ORDER_OPS_STAFF_TOKENS="noura=...,fahad=..."  # one token per staff member named in the configuration
    python3 -m order_ops.server --port 8765

    python3 -m order_ops.server --demo-tokens          # prints random tokens for a local trial

Endpoints (JSON in, JSON out; the full contract is in 2-architecture/README.md)
    GET  /health                                   no token
    POST /v1/messages          {"from": "05...", "text": "..."}                 channel token
    GET  /v1/approvals                                                          any staff token
    POST /v1/approvals/<id>    {"decision": "approve" | "reject"}               that person's staff token
    GET  /v1/handoffs                                                           any staff token
    POST /v1/handoffs/<id>     {"action": "resolve"}                            that person's staff token

Who approved is taken from the token, never from the request body: a person can only approve as themselves,
and the application then checks that their role allows it. The channel token cannot approve, and a staff
token cannot post customer messages. `from` is trusted as the number the channel verified; whatever holds the
channel token must be the code that checked the channel provider's signature (tools/store_adapter.py).

It listens on 127.0.0.1 only and refuses to start without the channel token and at least one staff token,
all different. It is a teaching server: no TLS, no rate limit, one process, one request at a time. In front
of real traffic it needs a TLS proxy, a rate limit and the provider's signature check, as 5-pilot/README.md
requires.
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
from .audit import AuditDamaged
from .cli import DEFAULT_STATE
from .statelock import StateBusy

MAX_BODY = 16 * 1024


def parse_staff_tokens(text):
    """'noura=abc,fahad=def' -> {'noura': 'abc', 'fahad': 'def'}."""
    tokens = {}
    for part in (text or "").split(","):
        name, _, token = part.strip().partition("=")
        if name and token:
            tokens[name.strip()] = token.strip()
    return tokens


def make_handler(agent, channel_token, staff_tokens):
    lock = threading.Lock()

    class Handler(BaseHTTPRequestHandler):
        server_version = "order-ops/1.1"
        timeout = 15                       # a client that stops sending does not hold the server

        def log_message(self, fmt, *args):  # request lines hold no message text; quiet unless asked
            if os.environ.get("ORDER_OPS_HTTP_LOG") == "1":
                BaseHTTPRequestHandler.log_message(self, fmt, *args)

        def _send(self, status, body):
            data = json.dumps(body, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

        def _bearer(self):
            header = self.headers.get("Authorization", "")
            return header[7:] if header.startswith("Bearer ") else ""

        def _is_channel(self):
            token = self._bearer()
            return bool(token) and hmac.compare_digest(token.encode(), channel_token.encode())

        def _staff(self):
            """The staff member this token belongs to, or None. Every token is compared, in constant time each."""
            token, found = self._bearer().encode(), None
            for name, expected in staff_tokens.items():
                if token and hmac.compare_digest(token, expected.encode()):
                    found = name
            return found

        def _body(self):
            raw = self.headers.get("Content-Length")
            length = int(raw) if raw and raw.isdigit() else -1
            if not 0 <= length <= MAX_BODY:
                raise ValueError("a Content-Length between 0 and %d is required" % MAX_BODY)
            body = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
            if not isinstance(body, dict):
                raise ValueError("the body must be a JSON object")
            return body

        def _guard(self, work):
            try:
                with lock:
                    return work()
            except Exception as error:         # the client learns that it failed, not how
                sys.stderr.write("order-ops server error: %s\n" % type(error).__name__)
                return self._send(500, {"error": "internal error"})

        def do_GET(self):
            if self.path == "/health":
                return self._send(200, {"ok": True, "mode": agent.config["mode"], "stopped": agent.stopped()})
            if self.path in ("/v1/approvals", "/v1/handoffs"):
                if not self._staff():
                    return self._send(401, {"error": "a staff token is required"})
                if self.path == "/v1/approvals":
                    return self._guard(lambda: self._send(200, {"pending": agent.pending_approvals()}))
                return self._guard(lambda: self._send(200, {"open": agent.open_handoffs()}))
            return self._send(404, {"error": "not found"})

        def do_POST(self):
            try:
                body = self._body()
            except (ValueError, UnicodeDecodeError):
                return self._send(400, {"error": "a JSON object body with a valid Content-Length is required"})
            if self.path == "/v1/messages":
                if not self._is_channel():
                    return self._send(401, {"error": "the channel token is required"})
                if not isinstance(body.get("from"), str) or not isinstance(body.get("text"), str) or set(body) - {"from", "text"}:
                    return self._send(400, {"error": "exactly 'from' and 'text' are required, both strings"})
                return self._guard(lambda: self._send(200, agent.handle(body["from"], body["text"])))
            for prefix in ("/v1/approvals/", "/v1/handoffs/"):
                if self.path.startswith(prefix):
                    person = self._staff()
                    if not person:
                        return self._send(401, {"error": "a staff token is required"})
                    if "approver" in body or "by" in body:
                        return self._send(400, {"error": "the name comes from the token; do not send one"})
                    item = self.path[len(prefix):]
                    if prefix == "/v1/approvals/":
                        if body.get("decision") not in ("approve", "reject"):
                            return self._send(400, {"error": "decision must be approve or reject"})

                        def decide():
                            out = agent.decide(item, person, body["decision"])
                            return self._send(200 if out["ok"] else 403, out)
                        return self._guard(decide)
                    if body.get("action") != "resolve":
                        return self._send(400, {"error": "action must be resolve"})

                    def resolve():
                        out = agent.resolve_handoff(item, person)
                        return self._send(200 if out["ok"] else 403, out)
                    return self._guard(resolve)
            return self._send(404, {"error": "not found"})

    return Handler


def make_server(agent, channel_token, staff_tokens, port=0):
    if not channel_token or not staff_tokens:
        raise ValueError("ORDER_OPS_CHANNEL_TOKEN and at least one name=token pair in ORDER_OPS_STAFF_TOKENS are required")
    every = [channel_token] + list(staff_tokens.values())
    if len(set(every)) != len(every):
        raise ValueError("every token must be different")
    if any(len(t) < 16 for t in every):
        raise ValueError("every token needs at least 16 characters")
    unknown = sorted(n for n in staff_tokens if n not in agent.config["approvers"])
    if unknown:
        raise ValueError("no such staff member in the configuration: %s" % ", ".join(unknown))
    return HTTPServer(("127.0.0.1", port), make_handler(agent, channel_token, staff_tokens))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Local HTTP API for the reference agent")
    parser.add_argument("--config", default="config/default.json")
    parser.add_argument("--state", default=DEFAULT_STATE)
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--demo-tokens", action="store_true", help="generate random tokens and print them")
    args = parser.parse_args(argv)
    try:
        agent = Agent(args.config, state_dir=args.state)
    except (ValueError, StateBusy, AuditDamaged) as error:
        print("Not started: %s" % error)
        return 2
    channel = os.environ.get("ORDER_OPS_CHANNEL_TOKEN")
    staff = parse_staff_tokens(os.environ.get("ORDER_OPS_STAFF_TOKENS"))
    if args.demo_tokens:
        channel = secrets.token_urlsafe(24)
        staff = {name: secrets.token_urlsafe(24) for name in agent.config["approvers"]}
        print("channel token: %s" % channel)
        for name, token in staff.items():
            print("staff token for %s: %s" % (name, token))
    try:
        server = make_server(agent, channel, staff, args.port)
    except ValueError as error:
        agent.close()
        print("Not started: %s. Set the tokens, or use --demo-tokens for a local trial." % error)
        return 2
    print("Listening on http://127.0.0.1:%d with %s. Ctrl+C to stop." % (server.server_port, args.config))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        agent.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
