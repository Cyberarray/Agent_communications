# Test v78: Deep cross-language round-trip validation (Lisp -> Flux -> Lisp)
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip(self):
        data = {"type": "intent", "payload": {"action": "compute", "value": 42}}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
