import unittest
from langs.nova.to_flux import to_flux
from langs.flux.from_flux import from_flux

class TestNovaFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        nova_code = "let x = 10;"
        flux_ir = to_flux(nova_code)
        nova_back = from_flux(flux_ir)
        self.assertEqual(nova_code.strip(), nova_back.strip())

if __name__ == '__main__':
    unittest.main()
