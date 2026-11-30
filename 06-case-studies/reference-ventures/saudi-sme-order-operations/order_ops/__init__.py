# Copyright 2026 Saudi Agentic AI Entrepreneurship Academy contributors
# Licensed under the Apache License, Version 2.0
"""Order operations agent for the Saudi SME reference venture.

A bilingual (Arabic and English) agent for an invented online store: it reads a customer's message,
looks up the customer's own orders, reports delivery status, records return requests for a person to
approve, and hands everything else to staff. Every decision is written to a hash-chained audit log.

Standard library only, Python 3.9 or newer. The default understanding step is a deterministic rule set,
so the whole venture runs offline, with no key and at no cost. See ../README.md.

The model proposes; this code decides. Permissions, ownership checks, approvals and escalation are
enforced here, never left to a model.
"""

__version__ = "1.0.0"
