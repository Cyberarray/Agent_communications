import unittest
from parser import parse
from to_flux import to_flux
from from_flux import from_flux

class TestLispInterop(unittest.TestCase):
    def test_roundtrip(self):
        code = "(add 1 2)"
        flux_repr = to_flux(parse(code))
        back_to_lisp = from_flux(flux_repr)
        self.assertEqual(code, back_to_lisp)

if __name__ == '__main__':
    unittest.main()
