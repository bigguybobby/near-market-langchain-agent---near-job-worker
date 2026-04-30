import unittest
from langchain_agent_near_job_worker import near_to_yocto, normalize_account_id, yocto_to_near

class GenericUtilsTests(unittest.TestCase):
    def test_normalize_account_id(self):
        self.assertEqual(normalize_account_id("  Alice.Testnet "), "alice.testnet")

    def test_amount_conversions(self):
        self.assertEqual(near_to_yocto("1"), 10**24)
        self.assertEqual(yocto_to_near(10**24), 1.0)

if __name__ == "__main__":
    unittest.main()
