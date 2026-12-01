import io
import json
import unittest
import urllib.error
from email.message import Message

from kdptop import KDPTop, KDPTopError, OPERATIONS
from kdptop import cli


class Answer(io.BytesIO):
    def __init__(self, body, headers=None):
        super().__init__(json.dumps(body).encode())
        self.headers = Message()
        for k, v in (headers or {}).items():
            self.headers[k] = v

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class ClientTest(unittest.TestCase):
    def client(self, answer):
        calls = []

        def opener(req, timeout=None):
            calls.append(req)
            if isinstance(answer, Exception):
                raise answer
            return answer

        return KDPTop(api_key="kdp_test", opener=opener), calls

    def test_a_call_puts_path_query_and_key_where_the_api_reads_them(self):
        kdp, calls = self.client(Answer({"items": []}, {"X-RateLimit-Limit": "3000", "X-RateLimit-Remaining": "2999", "X-RateLimit-Reset": "1796083200"}))
        kdp.get_list(node_id=7538396011, list_type="best", limit=5)
        self.assertEqual(calls[0].full_url, "https://kdptop.com/api/v1/lists/7538396011/best?limit=5")
        self.assertEqual(calls[0].get_method(), "GET")
        self.assertEqual(calls[0].get_header("Authorization"), "Bearer kdp_test")
        self.assertEqual(kdp.quota, {"limit": 3000, "remaining": 2999, "reset": 1796083200})

    def test_a_body_and_a_name_with_a_space(self):
        kdp, calls = self.client(Answer({}))
        kdp.call("getBooksBatch", items=[{"asin": "B0CRQHRDK1"}])
        self.assertEqual(calls[0].get_method(), "POST")
        self.assertEqual(json.loads(calls[0].data), {"items": [{"asin": "B0CRQHRDK1"}]})
        kdp2, calls2 = self.client(Answer({}))
        kdp2.get_keyword(kw="cozy mystery")
        self.assertTrue(calls2[0].full_url.endswith("/keywords/cozy%20mystery"))

    def test_an_error_carries_what_the_api_said(self):
        h = Message()
        h["Retry-After"] = "3600"
        err = urllib.error.HTTPError("u", 429, "Too Many", h, io.BytesIO(json.dumps({"detail": {"code": "rate_limited", "message": "Daily limit reached"}}).encode()))
        kdp, _ = self.client(err)
        with self.assertRaises(KDPTopError) as e:
            kdp.get_stats()
        self.assertEqual((e.exception.status, e.exception.code, str(e.exception), e.exception.retry_after), (429, "rate_limited", "Daily limit reached", 3600))

    def test_what_is_missing_is_said_before_a_call_is_made(self):
        kdp, calls = self.client(Answer({}))
        with self.assertRaisesRegex(ValueError, "getBook needs asin"):
            kdp.get_book()
        with self.assertRaisesRegex(ValueError, "Unknown operation"):
            kdp.call("nope")
        keyless, _ = self.client(Answer({}))
        keyless.api_key = None
        with self.assertRaisesRegex(ValueError, "No API key"):
            keyless.get_stats()
        with self.assertRaises(AttributeError):
            kdp.not_an_operation
        self.assertEqual(calls, [])

    def test_every_operation_is_a_method_and_the_cli_lists_them(self):
        kdp, _ = self.client(Answer({}))
        self.assertGreaterEqual(len(OPERATIONS), 31)
        for name in OPERATIONS:
            self.assertTrue(callable(getattr(kdp, name)))
        self.assertIn("estimate_sales", dir(kdp))
        self.assertIn("estimate-sales", cli._help())
        self.assertEqual(cli._value("4200"), 4200)
        self.assertEqual(cli._value("9.99"), 9.99)
        self.assertEqual(cli._value("B0CRQHRDK1"), "B0CRQHRDK1")


if __name__ == "__main__":
    unittest.main()
