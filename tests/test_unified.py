import unittest
from anarchy_dorks import Client, LegacyClient, LegacySubClient
class UnifiedPackageTests(unittest.TestCase):
    def test_exports(self):
        self.assertTrue(callable(Client))
        self.assertTrue(callable(LegacyClient))
        self.assertTrue(callable(LegacySubClient))
if __name__ == "__main__":
    unittest.main()
