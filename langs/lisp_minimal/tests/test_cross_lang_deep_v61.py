# Cross-language deep round-trip test v61
import unittest
from interop import FluxInterop

class TestLispFluxInteropV61(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "test", "payload": "deep_v61_data"}
        flux_data = FluxInterop.to_flux(data)
        lisp_data = FluxInterop.from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
