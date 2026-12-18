import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeep(unittest.TestCase):
    def test_complex_nested_structure(self):
        # Test a complex nested structure that requires robust serialization
        original = {"type": "call", "func": "add", "args": [1, {"type": "call", "func": "mul", "args": [2, 3]}]}
        flux_repr = to_flux(original)
        roundtrip = from_flux(flux_repr)
        self.assertEqual(original, roundtrip)

if __name__ == '__main__':
    unittest.main()
