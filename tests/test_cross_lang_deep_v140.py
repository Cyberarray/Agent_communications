import unittest
from langs.flux.interop import FluxInterop
from langs.lisp_minimal.interop import LispInterop

class TestFluxLispInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "test", "payload": "hello_world"}
        flux_data = FluxInterop.to_flux(data)
        lisp_data = LispInterop.from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
