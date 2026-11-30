# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Shared set-up for the reference venture's five test files. Not a test file itself.

    test_reference_venture_unit.py         one function or class at a time
    test_reference_venture_integration.py  the agent with its state, command line, HTTP API and replay
    test_reference_venture_security.py     attempts to get past the permission model
    test_reference_venture_regression.py   one test per defect found so far, so none returns
    test_reference_venture_acceptance.py   the evaluation suites against the acceptance criteria

Everything runs on invented data, offline. No test contacts a model, a channel or a store platform.
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENTURE = os.path.join(ROOT, "06-case-studies", "reference-ventures", "saudi-sme-order-operations")
if VENTURE not in sys.path:
    sys.path.insert(0, VENTURE)

from order_ops import cli  # noqa: E402
from order_ops.agent import Agent, load_config  # noqa: E402
from order_ops.orders import SimulatedOrderSystem  # noqa: E402

# Local test servers must be reached directly even on a machine that has an HTTP proxy configured.
for _name in ("NO_PROXY", "no_proxy"):
    os.environ[_name] = ",".join(filter(None, [os.environ.get(_name), "127.0.0.1", "localhost"]))

CONFIG = "config/default.json"
RETURN_MESSAGE = "ابي ارجع المطحنة، الطلب S-2004"      # sender 0500000104, eligible


def paths(config=None):
    config = config or load_config(CONFIG)
    return (os.path.normpath(os.path.join(VENTURE, config["store_dataset"])),
            os.path.normpath(os.path.join(VENTURE, config["venture_data"])))


def fresh(faults=None, fail_times=None, understanding=None, **overrides):
    """A new in-memory agent with its own simulated order system."""
    config = load_config(CONFIG)
    config.update(overrides)
    store, data = paths(config)
    return Agent(config, system=SimulatedOrderSystem(store, data, faults, fail_times), understanding=understanding)


class StateCase(unittest.TestCase):
    """A test with its own state folder, removed afterwards."""

    def setUp(self):
        self.state = tempfile.mkdtemp(prefix="order-ops-test-")
        self.addCleanup(shutil.rmtree, self.state, True)

    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cli.main(["--state", self.state] + list(args))
        return code, out.getvalue(), err.getvalue()

    def audit_path(self):
        return os.path.join(self.state, "audit.jsonl")
