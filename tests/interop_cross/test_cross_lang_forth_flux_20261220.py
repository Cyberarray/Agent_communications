import unittest
from langs.flux.interop import to_flux, from_flux
from langs.forth_minimal.interop import to_flux as forth_to_flux, from_flux as forth_from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "forth_to_flux"}
        flux_data = forth_to_flux(data)
        forth_data = forth_from_flux(flux_data)
        self.assertEqual(data, forth_data)

if __name__ == '__main__':
    unittest.main()
