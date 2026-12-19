# Lisp_minimal cross-language deep round-trip test v92
import unittest
from langs.lisp_minimal.interop import to_flux, from_flux

class TestLispFluxRoundtripV92(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v92_test_data"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
