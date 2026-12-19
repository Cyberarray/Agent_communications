# Test for cross-language deep round-trip consistency
import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV113(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "v113"}
        self.assertEqual(data, FluxInterop.roundtrip(data))

if __name__ == '__main__':
    unittest.main()
