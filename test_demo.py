import unittest

from demo import sample
from preflight import Snapshot, check


class Preflight(unittest.TestCase):
    def test_space(self):
        self.assertIn("检查通过", check(sample, "demo", 1536, 512))
        self.assertIn("缩短 1 个", check(sample, "demo", 1537, 512))

    def test_model(self):
        self.assertIn("名称", check(sample, "other", 1, 1))
        self.assertIn("等待", check(lambda: Snapshot("demo", False, 0), "demo", 1, 1))

    def test_timeout(self):
        def unavailable():
            raise TimeoutError

        self.assertEqual(check(unavailable, "demo", 100, 20), "无法连接服务")

    def test_invalid(self):
        with self.assertRaises(ValueError):
            check(sample, "demo", -1, 1)
