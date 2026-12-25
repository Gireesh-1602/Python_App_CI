import unittest
from app import get_status


class TestApp(unittest.TestCase):
    def test_status_ok(self):
        self.assertEqual(get_status()["status"], "ok")


if __name__ == "__main__":
    unittest.main()
