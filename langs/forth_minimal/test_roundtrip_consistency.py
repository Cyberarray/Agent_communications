import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestForthFluxRoundtripConsistency(unittest.TestCase):
    def test_complex_roundtrip(self):
        code = ": square dup * ; 5 square ."
        flux_repr = to_flux(code)
        forth_repr = from_flux(flux_repr)
        self.assertEqual(code.strip(), forth_repr.strip())

if __name__ == '__main__':
    unittest.main()
