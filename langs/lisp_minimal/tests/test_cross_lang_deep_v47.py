import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripV47(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        original = "(define x 10)"
        flux_rep = to_flux(original)
        back = from_flux(flux_rep)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
