import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestLispFluxRoundtripStressV3(unittest.TestCase):
    def test_complex_nested_structures(self):
        # Test deep nesting and complex types
        data = {"a": [1, 2, {"b": [3, 4, {"c": 5}]}], "d": "string_val"}
        flux = to_flux(data)
        roundtrip = from_flux(flux)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
