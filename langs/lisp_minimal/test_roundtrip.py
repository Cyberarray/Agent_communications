import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_basic(self):
        code = "(define x 10)"
        flux = to_flux(code)
        back = from_flux(flux)
        self.assertEqual(code, back)

if __name__ == '__main__':
    unittest.main()
