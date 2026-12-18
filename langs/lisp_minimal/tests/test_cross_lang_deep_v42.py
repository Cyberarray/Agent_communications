# Lisp Minimal Cross-Language Deep Round-Trip Test v42
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTripV42(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "expression", "value": "(+ 1 2 3)", "meta": "v42"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
