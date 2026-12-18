# Lisp Minimal Cross-Language Deep Round-Trip Test v40
# Validates interop consistency with flux
import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_v40(self):
        data = {"type": "expression", "value": "(+ 1 2 3)"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
