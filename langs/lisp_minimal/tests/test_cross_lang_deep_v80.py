# Cross-language deep round-trip test v80
# Target: lisp_minimal <-> flux
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTripV80(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v80_test_payload"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
