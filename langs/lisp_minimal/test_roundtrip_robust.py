import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispFluxRoundtrip(unittest.TestCase):
    def test_roundtrip_complex(self):
        original = "(define x 10)"
        flux_ir = to_flux(original)
        back = from_flux(flux_ir)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
