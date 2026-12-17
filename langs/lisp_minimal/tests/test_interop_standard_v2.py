import unittest
from interop import to_flux, from_flux

class TestLispInteropStandard(unittest.TestCase):
    def test_roundtrip_identity(self):
        data = {"type": "expression", "value": "(+ 1 2)"}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
