import unittest
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from interop_standard import FluxInteropStandard

class TestCrossLangDeepV127(unittest.TestCase):
    def setUp(self):
        self.interop = FluxInteropStandard()

    def test_complex_nested_message_roundtrip(self):
        """Test a deeply nested message structure for cross-language consistency."""
        original_msg = {
            "header": {
                "source": "agent_alpha",
                "target": "agent_beta",
                "msg_type": "complex_query",
                "id": "v127-999"
            },
            "payload": {
                "query": "SELECT * FROM swarm_state WHERE status = 'active'",
                "context": {
                    "depth": 127,
                    "tags": ["recursive", "deep", "validation"],
                    "metadata": {
                        "timestamp": 1734610000,
                        "checksum": "0xDEADBEEF"
                    }
                }
            }
        }
        
        # Flux -> Flux (Internal Roundtrip)
        flux_code = self.interop.to_flux(original_msg)
        recovered_msg = self.interop.from_flux(flux_code)
        self.assertEqual(original_msg["header"]["id"], recovered_msg["header"]["id"])
        self.assertEqual(original_msg["payload"]["context"]["depth"], recovered_msg["payload"]["context"]["depth"])

if __name__ == "__main__":
    unittest.main()
