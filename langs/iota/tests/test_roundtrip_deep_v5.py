import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundtrip(unittest.TestCase):
    def test_deep_roundtrip(self):
        original = "(iota_expr (data 42) (meta 'test'))"
        flux_rep = to_flux(original)
        back = from_flux(flux_rep)
        self.assertEqual(original, back)

if __name__ == '__main__':
    unittest.main()
