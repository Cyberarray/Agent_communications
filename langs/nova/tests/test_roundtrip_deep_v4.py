import unittest
from interop import to_flux, from_flux

class TestNovaRoundtripDeepV4(unittest.TestCase):
    def test_roundtrip_v4(self):
        # Deep nested structure test
        data = {"type": "call", "func": "map", "args": [{"type": "lambda", "body": {"type": "add", "val": 1}}, [1, 2, 3]]}
        flux_data = to_flux(data)
        nova_data = from_flux(flux_data)
        self.assertEqual(data, nova_data)

if __name__ == "__main__":
    unittest.main()
