import unittest
from interop import to_flux, from_flux

class TestIotaFluxRoundtripDeep(unittest.TestCase):
    def test_complex_nested_structure(self):
        original = {"type": "iota_expr", "value": {"op": "add", "args": [1, 2, {"op": "mul", "args": [3, 4]}]}}
        flux_repr = to_flux(original)
        iota_repr = from_flux(flux_repr)
        self.assertEqual(original, iota_repr)

if __name__ == "__main__":
    unittest.main()
