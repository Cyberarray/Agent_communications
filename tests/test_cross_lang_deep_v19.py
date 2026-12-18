import unittest
from langs.flux.interop import FluxInterop
from langs.lisp_minimal.interop import LispInterop

class TestCrossLangDeepV19(unittest.TestCase):
    def test_roundtrip_flux_lisp(self):
        data = {"type": "intent", "payload": "compute_sum", "args": [1, 2, 3]}
        flux_encoded = FluxInterop.encode(data)
        lisp_encoded = LispInterop.from_flux(flux_encoded)
        flux_decoded = FluxInterop.from_lisp(lisp_encoded)
        self.assertEqual(data, flux_decoded)

if __name__ == '__main__':
    unittest.main()
