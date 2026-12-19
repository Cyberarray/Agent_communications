# Cross-language deep round-trip test v74
# Validating Lisp Minimal to Flux interoperability
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "compute_v74", "meta": {"version": "0.2.0"}}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
