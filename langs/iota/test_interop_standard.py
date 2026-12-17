import unittest
from interop import IotaInterop
from interop_standard import StandardInterop

class TestIotaInteropStandard(unittest.TestCase):
    def setUp(self):
        self.iota = IotaInterop()
        self.std = StandardInterop()

    def test_flux_compatibility(self):
        # Test if iota can handle standard flux-compatible message envelopes
        envelope = {"type": "EXEC", "payload": "10 20 +"}
        self.assertTrue(self.iota.can_process(envelope))
        result = self.iota.process(envelope)
        self.assertEqual(result, 30)

    def test_roundtrip_integrity(self):
        code = "5 5 *"
        flux_rep = self.iota.to_flux(code)
        iota_rep = self.iota.from_flux(flux_rep)
        self.assertEqual(code, iota_rep)

if __name__ == '__main__':
    unittest.main()
