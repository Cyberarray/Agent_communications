# Test for cross-language interoperability: flux <-> lisp_minimal
import unittest
from langs.flux.interop import to_flux, from_flux
from langs.lisp_minimal.interop import to_flux as lisp_to_flux, from_flux as lisp_from_flux

class TestFluxLispInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "message", "payload": "hello_world_v19"}
        flux_data = lisp_to_flux(data)
        result = lisp_from_flux(flux_data)
        self.assertEqual(data, result)

if __name__ == '__main__':
    unittest.main()
