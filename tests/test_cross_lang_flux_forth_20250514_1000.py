import unittest
from langs.flux.interop import to_flux, from_flux
from langs.forth_minimal.interop import to_flux as forth_to_flux, from_flux as forth_from_flux

class TestFluxForthRoundTrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "ping"}
        flux_data = to_flux(data)
        forth_data = forth_to_flux(flux_data)
        result = from_flux(forth_from_flux(forth_data))
        self.assertEqual(data, result)

if __name__ == '__main__':
    unittest.main()
