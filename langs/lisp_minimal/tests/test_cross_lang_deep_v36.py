# Cross-language deep round-trip test v36
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v36(self):
        data = {"type": "call", "target": "agent_01", "payload": {"op": "add", "args": [1, 2]}}
        flux_data = lisp_to_flux(data)
        lisp_data = flux_to_lisp(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
