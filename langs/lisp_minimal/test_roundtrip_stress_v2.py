import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispFluxRoundtripStress(unittest.TestCase):
    def test_complex_nested_expression(self):
        expr = "(add (mul 2 3) (sub 10 4))"
        flux = to_flux(expr)
        roundtrip = from_flux(flux)
        self.assertEqual(expr, roundtrip)

if __name__ == '__main__':
    unittest.main()
