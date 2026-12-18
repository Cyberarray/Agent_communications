import unittest
from flux.interop import FluxInterop
from lisp_minimal.interop import LispInterop

class TestCrossLangDeepV9(unittest.TestCase):
    def test_flux_lisp_roundtrip(self):
        data = {"intent": "test", "payload": "deep_v9_cross_lang"}
        flux_encoded = FluxInterop.encode(data)
        lisp_encoded = LispInterop.from_flux(flux_encoded)
        flux_decoded = LispInterop.to_flux(lisp_encoded)
        self.assertEqual(data, flux_decoded)

if __name__ == '__main__':
    unittest.main()
