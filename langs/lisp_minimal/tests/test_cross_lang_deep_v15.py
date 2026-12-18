import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test complex nested structure roundtrip
        data = {"type": "call", "func": "add", "args": [1, 2, {"type": "call", "func": "mul", "args": [3, 4]}]}
        flux_repr = to_flux(data)
        back = from_flux(flux_repr)
        self.assertEqual(data, back)

if __name__ == "__main__":
    unittest.main()
