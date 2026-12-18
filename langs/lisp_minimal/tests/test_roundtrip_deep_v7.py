import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundtripDeepV7(unittest.TestCase):
    def test_complex_nested_structure(self):
        data = {"type": "call", "func": "add", "args": [1, {"type": "call", "func": "mul", "args": [2, 3]}]}
        flux_data = to_flux(data)
        roundtrip = from_flux(flux_data)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
