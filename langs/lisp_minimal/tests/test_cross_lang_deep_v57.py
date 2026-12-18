# Test: Cross-language round-trip deep v57
# Target: lisp_minimal <-> flux
import unittest
from interop import to_flux, from_flux

class TestLispFluxDeepV57(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "expression", "value": "(add 1 2)"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
