import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTripV28(unittest.TestCase):
    def test_deep_roundtrip(self):
        data = {"type": "expression", "value": "(+ 1 (* 2 3))", "meta": "v28"}
        flux_data = to_flux(data)
        roundtrip = from_flux(flux_data)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
