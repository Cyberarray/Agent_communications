import unittest
from langs.forth_minimal.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "compute", "payload": 42}
        flux_data = to_flux(data)
        forth_data = from_flux(flux_data)
        self.assertEqual(data, forth_data)

if __name__ == "__main__":
    unittest.main()
