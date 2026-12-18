import unittest
from interop import flux_to_zeta, zeta_to_flux

class TestZetaFluxRoundTrip(unittest.TestCase):
    def test_deep_roundtrip_v8(self):
        # Representative complex structure
        data = {"type": "call", "target": "agent_01", "payload": {"op": "add", "args": [1, 2, 3]}}
        flux_data = zeta_to_flux(flux_to_zeta(data))
        self.assertEqual(data, flux_data)

if __name__ == '__main__':
    unittest.main()
