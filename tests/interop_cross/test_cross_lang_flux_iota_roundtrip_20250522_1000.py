import unittest
from langs.flux.interop import to_flux, from_flux
from langs.iota.interop import to_flux as iota_to_flux, from_flux as iota_from_flux

class TestFluxIotaRoundtrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "hello_iota"}
        flux_data = to_flux(data)
        iota_data = iota_from_flux(flux_data)
        back_to_flux = iota_to_flux(iota_data)
        final_data = from_flux(back_to_flux)
        self.assertEqual(data, final_data)

if __name__ == '__main__':
    unittest.main()
