import unittest
from flux.interop import FluxInterop
from lisp_minimal.interop import LispInterop

class TestCrossLangDeepV12(unittest.TestCase):
    def test_roundtrip_flux_lisp(self):
        data = {"type": "intent", "payload": "ping"}
        flux_encoded = FluxInterop.encode(data)
        lisp_decoded = LispInterop.decode(flux_encoded)
        self.assertEqual(lisp_decoded["payload"], "ping")

if __name__ == '__main__':
    unittest.main()
