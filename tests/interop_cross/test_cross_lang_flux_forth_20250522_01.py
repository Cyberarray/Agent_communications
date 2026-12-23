import unittest
from langs.flux.interop import FluxInterop
from langs.forth_minimal.interop import ForthInterop

class TestFluxForthInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "test", "payload": 42}
        flux_data = FluxInterop.to_flux(data)
        forth_data = ForthInterop.from_flux(flux_data)
        self.assertEqual(forth_data["payload"], 42)

if __name__ == "__main__":
    unittest.main()
