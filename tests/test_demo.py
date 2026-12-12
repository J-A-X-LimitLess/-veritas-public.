import io
import json
import unittest
from unittest.mock import patch

from veritas_demo import (
    DEFAULT_CASES, case_payload, run, grok_result, validate_result, offline_result
)


class DemoTests(unittest.TestCase):
    def setUp(self):
        self.cases = json.loads(DEFAULT_CASES.read_text(encoding="utf-8"))
        self.payload = case_payload(self.cases[0])
        self.valid = {"case_id": self.payload["case_id"], "verdict": "supported",
                      "evidence_ids": ["E1"], "explanation": "Explicit in E1."}

    def test_offline_all_cases(self):
        records = run(self.cases, "offline")
        self.assertEqual(len(records), 3)
        self.assertTrue(all(record["matches_expected"] for record in records))
        self.assertTrue(all(record["provider"] == "offline" for record in records))

    def test_answer_key_not_in_payload(self):
        self.assertNotIn("expected", self.payload)

    def test_reject_unknown_citation(self):
        with self.assertRaises(ValueError):
            validate_result(self.payload, {**self.valid, "evidence_ids": ["invented"]})

    def test_definitive_verdict_needs_evidence(self):
        with self.assertRaises(ValueError):
            validate_result(self.payload, {**self.valid, "evidence_ids": []})

    def test_abstention_without_citation(self):
        result = {**self.valid, "verdict": "insufficient_evidence", "evidence_ids": []}
        self.assertEqual(validate_result(self.payload, result), result)

    def test_invalid_case_id_and_verdict(self):
        for update in ({"case_id": "wrong"}, {"verdict": "unknown"}, {"verdict": []}):
            with self.subTest(update=update), self.assertRaises(ValueError):
                validate_result(self.payload, {**self.valid, **update})

    def test_changed_offline_case_rejected(self):
        with self.assertRaises(ValueError):
            offline_result({**self.payload, "claim": "Different claim"})

    def test_duplicate_case_rejected(self):
        with self.assertRaises(ValueError):
            run([self.cases[0], self.cases[0]], "offline")

    def test_grok_api_request_and_response(self):
        envelope = {"id": "mock-id", "model": "mock-model", "status": "completed",
                    "output": [{"type":"message","content":[
                        {"type":"output_text","text":json.dumps(self.valid)}]}]}
        def opener(request, timeout):
            body = json.loads(request.data)
            self.assertEqual(request.full_url, "https://api.x.ai/v1/responses")
            self.assertEqual(body["model"], "mock-model")
            self.assertFalse(body["store"])
            self.assertNotIn("expected", json.loads(body["input"][1]["content"]))
            self.assertEqual(request.get_header("Authorization"), "Bearer test-only")
            return io.BytesIO(json.dumps(envelope).encode())
        result, meta = grok_result(self.payload, "mock-model", "test-only", opener)
        self.assertEqual(result, self.valid)
        self.assertEqual(meta["returned_model"], "mock-model")
        self.assertEqual(len(meta["response_sha256"]), 64)

    def test_missing_api_key_fails_closed(self):
        with self.assertRaises(ValueError):
            grok_result(self.payload, "grok-example", "")


if __name__ == "__main__":
    unittest.main()
