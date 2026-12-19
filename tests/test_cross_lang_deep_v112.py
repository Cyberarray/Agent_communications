import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV112(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test for flux interop
        data = {"intent": "EXEC", "payload": "42", "origin": "flux"}
        interop = FluxInterop()
        flux_obj = interop.to_flux(data)
        back = interop.from_flux(flux_obj)
        self.assertEqual(data, back)

if __name__ == "__main__":
    unittest.main()
