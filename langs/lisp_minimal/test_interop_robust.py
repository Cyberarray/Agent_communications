import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispFluxRobust(unittest.TestCase):
    def test_roundtrip_complex(self):
        cases = [
            "(define x 10)",
            "(lambda (x) (+ x 1))",
            "(if (> x 0) 1 0)",
            "(begin (define a 1) (define b 2) (+ a b))"
        ]
        for code in cases:
            flux = to_flux(code)
            back = from_flux(flux)
            self.assertEqual(code, back, f"Failed roundtrip for: {code}")

if __name__ == '__main__':
    unittest.main()
