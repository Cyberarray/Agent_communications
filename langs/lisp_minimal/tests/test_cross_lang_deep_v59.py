# Cross-language deep round-trip test v59
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_v59(self):
        data = {"type": "agent_msg", "payload": "v59_test_payload"}
        flux_data = lisp_to_flux(data)
        lisp_data = flux_to_lisp(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
