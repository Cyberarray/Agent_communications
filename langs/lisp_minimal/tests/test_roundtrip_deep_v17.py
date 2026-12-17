import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV17(unittest.TestCase):
    def test_complex_nested_structure(self):
        code = "(define x (list 1 2 (list 3 4)))"
        flux_rep = to_flux(code)
        roundtrip = from_flux(flux_rep)
        self.assertEqual(code, roundtrip)

if __name__ == '__main__':
    unittest.main()
