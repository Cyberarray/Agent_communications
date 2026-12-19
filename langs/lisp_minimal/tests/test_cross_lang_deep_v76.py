# Lisp Minimal Cross-Language Deep Round-Trip Test v76
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v76(self):
        data = {"type": "intent", "payload": "deep_v76_sync", "meta": {"version": "0.2.0"}}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
