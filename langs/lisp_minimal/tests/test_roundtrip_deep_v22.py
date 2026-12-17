import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV22(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test a complex nested structure that exercises the interop layer
        data = {"type": "call", "name": "add", "args": [1, {"type": "call", "name": "mul", "args": [2, 3]}]}
        flux_data = to_flux(data)
        roundtrip_data = from_flux(flux_data)
        self.assertEqual(data, roundtrip_data)

if __name__ == '__main__':
    unittest.main()
