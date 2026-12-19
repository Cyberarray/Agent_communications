import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV121(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip test for flux <-> lisp_minimal
        data = {"intent": "EXEC", "payload": "(* 2 3)"}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        back = interop.from_flux(flux_repr)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
