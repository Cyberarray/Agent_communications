import unittest
from langs.nova.to_flux import to_flux
from langs.nova.from_flux import from_flux

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        nova_code = "print(1)"
        flux_code = to_flux(nova_code)
        back_to_nova = from_flux(flux_code)
        self.assertEqual(nova_code, back_to_nova)

if __name__ == '__main__':
    unittest.main()
