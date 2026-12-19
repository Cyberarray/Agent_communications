import unittest
from langs.flux.interop import FluxInterop
from langs.forth_minimal.interop import ForthInterop

class TestFluxForthInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "ping"}
        flux_encoded = FluxInterop.to_flux(data)
        forth_encoded = ForthInterop.from_flux(flux_encoded)
        self.assertEqual(forth_encoded, data)

if __name__ == "__main__":
    unittest.main()
