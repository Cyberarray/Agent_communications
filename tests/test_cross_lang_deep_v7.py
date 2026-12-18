import unittest
from langs.zeta.interop import to_flux, from_flux
from langs.flux.interop import to_flux as flux_to_flux

class TestZetaFluxRoundTrip(unittest.TestCase):
    def test_roundtrip_v7(self):
        data = {"intent": "EXEC", "payload": "zeta_op_v7"}
        flux_rep = to_flux(data)
        zeta_rep = from_flux(flux_rep)
        self.assertEqual(zeta_rep["payload"], "zeta_op_v7")

if __name__ == "__main__":
    unittest.main()
