import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip(self):
        original = "(define x 10)"
        flux_rep = to_flux(original)
        back = from_flux(flux_rep)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
