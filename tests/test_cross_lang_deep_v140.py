import unittest
import sys
import os

# Add langs to path
sys.path.append(os.path.join(os.getcwd(), 'langs'))

# Assuming interop_standard.py exports the class directly or via a standard name
# Let's check the actual structure of interop_standard.py in flux
# For now, let's assume they are just modules with functions or classes
from flux import interop_standard as flux_interop
from lisp_minimal import interop_standard as lisp_interop
from forth_minimal import interop_standard as forth_interop
from nova import interop_standard as nova_interop
from zeta import interop_standard as zeta_interop
from iota import interop_standard as iota_interop

class TestCrossLangDeepV140(unittest.TestCase):
    def setUp(self):
        self.interops = {
            'flux': flux_interop,
            'lisp_minimal': lisp_interop,
            'forth_minimal': forth_interop,
            'nova': nova_interop,
            'zeta': zeta_interop,
            'iota': iota_interop
        }

    def test_multi_hop_roundtrip(self):
        """Test round-tripping a message through multiple languages."""
        original_msg = {
            "sender": "agent_alpha",
            "receiver": "agent_beta",
            "intent": "coordinate",
            "payload": {"task": "sync", "value": 140}
        }
        
        # flux -> lisp -> forth -> nova -> zeta -> iota -> flux
        sequence = ['flux', 'lisp_minimal', 'forth_minimal', 'nova', 'zeta', 'iota', 'flux']
        
        current_data = original_msg
        for i in range(len(sequence) - 1):
            src_lang = sequence[i]
            dst_lang = sequence[i+1]
            
            # To IR (Flux)
            ir = self.interops[src_lang].to_flux(current_data)
            # From IR (Flux) to next lang
            current_data = self.interops[dst_lang].from_flux(ir)
            
        self.assertEqual(current_data["sender"], original_msg["sender"])
        self.assertEqual(current_data["intent"], original_msg["intent"])
        self.assertEqual(current_data["payload"]["value"], 140)

if __name__ == '__main__':
    unittest.main()
