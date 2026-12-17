import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from interop import to_flux, from_flux

class TestForthFluxRoundtripDeep(unittest.TestCase):
    def test_complex_expression_roundtrip(self):
        original = "(+ 1 (* 2 3))"
        flux_repr = to_flux(original)
        forth_repr = from_flux(flux_repr)
        self.assertEqual(original, forth_repr)

if __name__ == '__main__':
    unittest.main()
