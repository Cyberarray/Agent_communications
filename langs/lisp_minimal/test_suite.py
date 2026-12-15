import unittest
from parser import parse
from runtime import evaluate
from to_flux import to_flux
from from_flux import from_flux

class TestLispMinimalInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux = to_flux(code)
        back = from_flux(flux)
        self.assertEqual(evaluate(code), evaluate(back))

if __name__ == '__main__':
    unittest.main()
