# Cross-language deep round-trip test v15
# Validates flux <-> lisp_minimal interop consistency
import unittest
from langs.flux.interop import to_flux, from_flux
from langs.lisp_minimal.interop import to_flux as lisp_to_flux, from_flux as lisp_from_flux

class TestFluxLispInteropV15(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": [1, 2, 3]}
        flux_data = to_flux(data)
        lisp_data = lisp_from_flux(flux_data)
        back_to_flux = lisp_to_flux(lisp_data)
        self.assertEqual(from_flux(back_to_flux), data)

if __name__ == "__main__":
    unittest.main()
