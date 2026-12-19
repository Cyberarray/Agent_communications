# Test for deep cross-language round-trip consistency
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestDeepRoundTripV97(unittest.TestCase):
    def test_roundtrip_v97(self):
        data = {"type": "intent", "payload": "deep_v97_test_payload"}
        flux_data = lisp_to_flux(data)
        lisp_data = flux_to_lisp(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
