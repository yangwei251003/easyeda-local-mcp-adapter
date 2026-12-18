import unittest
from server import Bridge, BridgeError
from report import report


class ReportTests(unittest.TestCase):
    def test_read_only(self):
        b = Bridge([1, 2, 3])

        def request(port, path, timeout):
            self.assertEqual(path, '/health')
            if port == 2:
                raise BridgeError('slow') from TimeoutError()
            return {'service': 'easyeda-bridge' if port == 1 else 'other'}

        b.request = request
        page = report(b)
        for title, port in [('已识别', 1), ('超时', 2), ('未确认', 3)]:
            self.assertIn(f'{title} · 1</h2><p>{port}</p>', page)
        with self.assertRaises(BridgeError):
            b.discover()
