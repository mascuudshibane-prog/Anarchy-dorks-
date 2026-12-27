import unittest
from anarchy_dorks.core.signing import signature, make_headers
class SigningTests(unittest.TestCase):
    def test_signature_deterministic(self):
        a = signature({"x": 1}, timestamp="123")
        b = signature({"x": 1}, timestamp="123")
        self.assertEqual(a, b)
    def test_headers_have_required_fields(self):
        h = make_headers("device", "session", {"a": 1})
        self.assertIn("x-anarchy-signature", h)
        self.assertEqual(h["ndcauth"], "sid=session")
if __name__ == '__main__': unittest.main()
