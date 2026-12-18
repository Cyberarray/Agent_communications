# Cross-language round-trip test v51
import unittest
from interop import flux_to_lisp, lisp_to_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_v51(self):
        data = {"type": "message", "payload": "v51_test_payload"}
        flux_data = lisp_to_flux(flux_to_lisp(data))
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
