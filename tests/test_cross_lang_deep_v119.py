import unittest
from flux.interop import FluxInterop

class TestCrossLangDeepV119(unittest.TestCase):
    def test_roundtrip_consistency(self):
        # Deep round-trip consistency check
        data = {"intent": "EXEC", "payload": "42"}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        back = interop.from_flux(flux_repr)
        self.assertEqual(data, back)

if __name__ == '__main__':
    unittest.main()
