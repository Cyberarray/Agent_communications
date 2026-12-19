# Test: Cross-language deep round-trip v70
# Language: lisp_minimal
# Target: flux
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTripV70(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v70_test_data"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
