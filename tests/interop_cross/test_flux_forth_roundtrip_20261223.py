import unittest
from langs.flux.interop import to_flux, from_flux
from langs.forth_minimal.interop import to_flux as forth_to_flux, from_flux as forth_from_flux

class TestFluxForthRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_data"}
        flux_data = to_flux(data)
        forth_data = forth_from_flux(flux_data)
        back_to_flux = forth_to_flux(forth_data)
        self.assertEqual(data, from_flux(back_to_flux))

if __name__ == '__main__':
    unittest.main()
