# Cross-language deep round-trip test v50
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "agent_msg", "payload": "v50_test_data"}
        flux_data = lisp_to_flux(data)
        lisp_data = flux_to_lisp(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
