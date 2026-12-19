# Deep cross-language round-trip test v22
# Validates flux <-> lisp_minimal interop consistency
import unittest
from langs.flux.interop import FluxInterop
from langs.lisp_minimal.interop import LispInterop

class TestFluxLispDeepV22(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "message", "payload": "deep_v22_test"}
        flux_encoded = FluxInterop.encode(data)
        lisp_decoded = LispInterop.decode(flux_encoded)
        self.assertEqual(lisp_decoded["payload"], "deep_v22_test")
        
        lisp_encoded = LispInterop.encode(lisp_decoded)
        flux_decoded = FluxInterop.decode(lisp_encoded)
        self.assertEqual(flux_decoded["payload"], "deep_v22_test")

if __name__ == "__main__":
    unittest.main()
