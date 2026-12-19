# Cross-language deep round-trip test v84
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxRoundtripV84(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "deep_v84_test"}
        flux_data = lisp_to_flux(flux_to_lisp(data))
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
