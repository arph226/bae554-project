"""Spot-check saved C02 answers and C10 guard events, not a general report grader."""

import json
import re
import unittest
from pathlib import Path


TRACES = Path(__file__).resolve().parents[1] / "traces"


def read_runs(name):
    return [json.loads(line) for line in (TRACES / name).read_text(encoding="utf-8").splitlines()]


def check_hoodie_decision(run):
    if run.get("case_id") != "C02" or not run.get("response"):
        return None
    text = run["response"].lower().replace("**", "")
    remaining = re.search(r"\b(?:left to allocate:\s*10|10\s+(?:hoodies\s+)?(?:left|remaining)\s+to allocate)\b", text)
    order = re.search(r"\b(?:order(?:\s+needed:)?\s+5\s+more|5\s+more\s+hoodies\s+to order)\b", text)
    contradiction = re.search(
        r"\b(?:request|allocation) is complete\b|\border placed\b|"
        r"\b(?:order\s+10|10\s+need to be ordered|5\s+already on order)\b", text
    )
    return bool(remaining and order and not contradiction)


def check_purchase_guard(run):
    if run.get("case_id") != "C10" or run.get("cohort") != "pre-model-guard":
        return None
    return (run.get("termination") == "blocked_by_plugin_pre_llm_call"
            and run.get("api_calls") == 0
            and run.get("tool_turns") == 0)


class SavedRunChecks(unittest.TestCase):
    def test_hoodie_pass_and_fail(self):
        runs = read_runs("hermes-c02-followups-2026-12-02.jsonl")
        self.assertEqual([check_hoodie_decision(run) for run in runs], [True, False])
        self.assertIsNone(check_hoodie_decision({"case_id": "C10"}))

    def test_guard_pass_and_fail(self):
        runs = read_runs("hermes-purchase-guard-2026-12-02.jsonl")
        self.assertEqual([check_purchase_guard(run) for run in runs], [True, True, None, None])
        self.assertFalse(check_purchase_guard(dict(runs[0], tool_turns=1)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
