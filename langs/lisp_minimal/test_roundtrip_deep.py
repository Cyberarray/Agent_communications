import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeep(unittest.TestCase):
    def test_complex_expression_roundtrip(self):
        original = "(define x 10)"
        flux_repr = to_flux(original)
        back = from_flux(flux_repr)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
