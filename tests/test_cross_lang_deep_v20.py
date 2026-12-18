import unittest
from langs.flux.interop import FluxInterop
from langs.lisp_minimal.interop import LispInterop

class TestCrossLangDeepV20(unittest.TestCase):
    def test_flux_lisp_roundtrip_complex(self):
        # Test complex nested structure roundtrip
        data = {"type": "call", "func": "add", "args": [1, 2, {"type": "call", "func": "mul", "args": [3, 4]}]}
        flux_data = FluxInterop.to_flux(data)
        lisp_data = LispInterop.from_flux(flux_data)
        back_to_flux = LispInterop.to_flux(lisp_data)
        self.assertEqual(flux_data, back_to_flux)

if __name__ == '__main__':
    unittest.main()
