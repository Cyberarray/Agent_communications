import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxDeepRoundTripV61(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "call", "target": "agent_a", "payload": {"op": "add", "args": [1, 2, 3]}}
        flux_data = lisp_to_flux(data)
        lisp_data = flux_to_lisp(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
