import unittest
from flux.interop import FluxInterop

class TestFluxDeepV130(unittest.TestCase):
    def test_roundtrip_v130(self):
        # Test deep interop structure
        data = {"type": "intent", "payload": {"id": 130, "action": "sync"}}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        back = interop.from_flux(flux_repr)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
