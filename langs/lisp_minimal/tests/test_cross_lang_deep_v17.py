import unittest
from interop import to_flux, from_flux

class TestCrossLangDeepV17(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test complex nested structure round-trip
        data = {"type": "call", "func": "add", "args": [1, 2, {"type": "nested", "val": 3}]}
        flux_data = to_flux(data)
        roundtrip_data = from_flux(flux_data)
        self.assertEqual(data, roundtrip_data)

if __name__ == '__main__':
    unittest.main()
