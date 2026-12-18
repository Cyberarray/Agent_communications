import unittest
from interop import to_flux, from_flux

class TestLispCrossLangDeepV34(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        # Test complex nested structure round-trip
        data = {"type": "call", "func": "add", "args": [1, 2, {"type": "call", "func": "mul", "args": [3, 4]}]}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
