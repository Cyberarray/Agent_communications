import unittest
from langs.flux.to_flux import to_flux
from langs.flux.from_flux import from_flux
from langs.iota.to_flux import to_flux as iota_to_flux
from langs.iota.from_flux import from_flux as iota_from_flux

class TestFluxIotaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        original = "(define x 10)"
        flux_repr = iota_to_flux(original)
        iota_repr = iota_from_flux(flux_repr)
        self.assertEqual(original, iota_repr)

if __name__ == '__main__':
    unittest.main()
