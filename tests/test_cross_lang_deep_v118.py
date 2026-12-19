# Cross-language round-trip test v118
# Validates flux <-> lisp_minimal interop consistency
import unittest
from flux.interop import FluxInterop
from lisp_minimal.interop import LispInterop

class TestCrossLangDeepV118(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3]}
        flux_encoded = FluxInterop.encode(data)
        lisp_encoded = LispInterop.from_flux(flux_encoded)
        flux_decoded = LispInterop.to_flux(lisp_encoded)
        self.assertEqual(data, flux_decoded)

if __name__ == '__main__':
    unittest.main()
