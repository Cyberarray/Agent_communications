# Lisp Minimal Cross-Language Round-Trip Test v66
# Validates deep interop with flux
import unittest
from interop import to_flux, from_flux

class TestLispFluxInterop(unittest.TestCase):
    def test_roundtrip_v66(self):
        data = {"type": "intent", "payload": "deep_v66_sync"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == '__main__':
    unittest.main()
