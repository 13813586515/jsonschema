"""Shared registry of extra ``allOf`` branches for the composite order schema.

Different feature modules contribute one validation branch each by importing
this list and appending to it at import time. The traversal-budget regression
test assembles the full order schema from ``EXTRA_ALLOF_BRANCHES`` so that the
combined cost of all registered branches stays observable.
"""
EXTRA_ALLOF_BRANCHES = []
