import unittest
from flux.interop import FluxInterop

class TestFluxCrossLangDeepV8(unittest.TestCase):
    def test_roundtrip_v8(self):
        # Deep round-trip test for flux interop
        data = {"intent": "test", "payload": {"value": 8, "nested": {"a": 1}}}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        recovered = interop.from_flux(flux_repr)
        self.assertEqual(data, recovered)

if __name__ == '__main__':
    unittest.main()
