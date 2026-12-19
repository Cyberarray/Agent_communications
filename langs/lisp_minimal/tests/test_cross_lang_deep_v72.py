# Test for cross-language interoperability (Lisp -> Flux -> Lisp)
import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_v72(self):
        data = {"type": "intent", "payload": "deep_v72_payload"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
