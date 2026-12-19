# Lisp Minimal Cross-Language Deep Round-Trip Test v87
import unittest
from interop import to_flux, from_flux

class TestLispInteropV87(unittest.TestCase):
    def test_roundtrip_v87(self):
        data = {"type": "test", "payload": "v87_deep_data"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
