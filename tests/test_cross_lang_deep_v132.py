import unittest
from flux.interop import FluxInterop

class TestFluxDeepV132(unittest.TestCase):
    def test_roundtrip_consistency(self):
        data = {"intent": "test", "payload": "v132_deep_consistency"}
        flux_encoded = FluxInterop.encode(data)
        decoded = FluxInterop.decode(flux_encoded)
        self.assertEqual(data, decoded)

if __name__ == '__main__':
    unittest.main()
