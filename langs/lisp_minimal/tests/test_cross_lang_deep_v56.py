import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxRoundTripV56(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "message", "payload": "deep_v56_test"}
        flux_data = lisp_to_flux(data)
        lisp_data = flux_to_lisp(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
