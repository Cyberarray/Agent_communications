import unittest
from langs.flux.interop import FluxInterop
from langs.lisp_minimal.interop import LispInterop

class TestCrossLangDeepV11(unittest.TestCase):
    def test_roundtrip_lisp_flux_lisp(self):
        # Test deep round-trip between Lisp and Flux
        data = {"type": "expression", "value": "(add 1 2)"}
        flux_data = LispInterop.to_flux(data)
        lisp_data = FluxInterop.from_flux(flux_data, target="lisp_minimal")
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
