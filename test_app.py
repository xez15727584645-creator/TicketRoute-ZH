import unittest
from unittest.mock import patch

from route import classify, redact


class TicketTests(unittest.TestCase):
    def test_chinese_around_email(self):
        self.assertEqual(redact("13800000000@example.com"), "[邮箱]")
        self.assertEqual(redact("请把发票发到demo@example.com谢谢"), "请把发票发到[邮箱]谢谢")

    def test_contacts(self):
        self.assertEqual(redact("138 0000 0000 a@example.com"), "[手机] [邮箱]")

    @patch("route.generate")
    def test_verify(self, model):
        model.return_value = {"类别": "退款", "依据": "我要退款"}
        self.assertEqual(classify("我要退款")[0], "退款")
        self.assertEqual(classify("快递呢")[0], "人工复核")

    @patch("route.generate")
    def test_limit(self, model):
        self.assertEqual(classify("问" * 1501)[0], "人工复核")
        model.assert_not_called()
