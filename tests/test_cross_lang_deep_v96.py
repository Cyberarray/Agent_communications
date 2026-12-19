# Lisp Minimal Cross-Language Deep Round-Trip Test v96
import unittest
from langs.lisp_minimal.interop import to_flux, from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_v96(self):
        data = "(define x 96)"
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
