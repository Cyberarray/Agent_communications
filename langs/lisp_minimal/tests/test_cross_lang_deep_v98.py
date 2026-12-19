# Test for cross-language deep round-trip consistency
import unittest
from interop import to_flux, from_flux

class TestLispDeepRoundTrip(unittest.TestCase):
    def test_roundtrip_v98(self):
        data = {"type": "intent", "payload": "deep_v98_test"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
