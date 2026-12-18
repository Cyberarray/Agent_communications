# Cross-language round-trip test: lisp_minimal <-> flux (v24)
import unittest
from interop import to_flux, from_flux

class TestCrossLangDeepV24(unittest.TestCase):
    def test_roundtrip_complex_structure(self):
        data = {"type": "agent_msg", "payload": {"id": "swarm-01", "content": "ping"}}
        flux_data = to_flux(data)
        lisp_data = from_flux(flux_data)
        self.assertEqual(data, lisp_data)

if __name__ == "__main__":
    unittest.main()
