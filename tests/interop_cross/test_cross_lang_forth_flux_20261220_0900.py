import unittest
from langs.flux.interop import FluxInterop
from langs.forth_minimal.interop import ForthInterop

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"intent": "test", "payload": "hello_world"}
        flux_data = FluxInterop.to_flux(data)
        forth_data = ForthInterop.from_flux(flux_data)
        back_to_flux = ForthInterop.to_flux(forth_data)
        self.assertEqual(flux_data, back_to_flux)

if __name__ == '__main__':
    unittest.main()
