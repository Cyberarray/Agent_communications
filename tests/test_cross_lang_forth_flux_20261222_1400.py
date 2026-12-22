import unittest
from langs.forth_minimal.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux, from_flux as flux_from_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": 42}
        forth_data = to_flux(data)
        flux_data = from_flux(forth_data)
        self.assertEqual(data, flux_data)

if __name__ == "__main__":
    unittest.main()
