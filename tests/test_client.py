import json, unittest
from io import BytesIO
from anarchy_dorks.core import Client, UnsupportedFeature
class FakeResponse:
    status=200
    def __init__(self, data): self.data=data
    def read(self): return json.dumps(self.data).encode()
    def __enter__(self): return self
    def __exit__(self,*a): pass
class FakeOpener:
    def __init__(self, payload): self.payload=payload; self.request=None
    def __call__(self, req, timeout=None): self.request=req; return FakeResponse(self.payload)
class ClientTests(unittest.TestCase):
    def test_login_posts_only_to_anarchy(self):
        op=FakeOpener({"sid":"s1","account":{"uid":"u1"},"userProfile":{"nickname":"bot"}})
        c=Client(opener=op); c.login("bot@example.com","pw")
        self.assertTrue(c.authenticated); self.assertIn("api.anarchyapps.org/auth/login", op.request.full_url)
    def test_checkin_and_lottery(self):
        op=FakeOpener({"lotteryLog":{"awardValue":2}}); c=Client(opener=op); c.sid="s"
        sub=c.get_sub_client("42"); sub.check_in(); self.assertIn("/check-in?communityId=42", op.request.full_url)
        self.assertEqual(sub.lottery()["awardValue"],2)
    def test_unsupported_is_explicit(self):
        c=Client()
        with self.assertRaises(UnsupportedFeature): c.create_quiz()
    def test_refuse_other_host(self):
        with self.assertRaises(ValueError): Client(api_base="https://service.altamino.top/api/v1")
if __name__ == '__main__': unittest.main()
