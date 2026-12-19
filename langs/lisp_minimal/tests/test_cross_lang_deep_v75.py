import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxDeepRoundTripV75(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "intent", "payload": {"action": "compute", "value": 42, "nested": [1, 2, 3]}}
        flux_data = lisp_to_flux(flux_to_lisp(data))
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
