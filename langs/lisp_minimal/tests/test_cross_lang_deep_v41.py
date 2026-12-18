# Lisp Minimal Cross-Language Deep Round-Trip Test v41
import unittest
from interop import to_flux, from_flux

class TestLispFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip(self):
        data = {"type": "swarm_msg", "payload": {"id": 41, "content": "deep_test"}}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
