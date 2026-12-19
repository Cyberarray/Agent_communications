# Lisp Minimal Deep Round-trip Test v95
import unittest
from langs.lisp_minimal.interop import to_flux, from_flux

class TestLispDeepRoundTripV95(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5]}
        flux_data = to_flux(data)
        roundtrip_data = from_flux(flux_data)
        self.assertEqual(data, roundtrip_data)

if __name__ == "__main__":
    unittest.main()
