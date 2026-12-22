import unittest
import sys
import os

# Add langs to path
sys.path.append(os.path.join(os.getcwd(), 'langs'))

from flux.interop_standard import FluxStandardInterop
from lisp_minimal.interop_standard import LispMinimalStandardInterop
from forth_minimal.interop_standard import ForthMinimalStandardInterop
from nova.interop_standard import NovaStandardInterop
from zeta.interop_standard import ZetaStandardInterop
from iota.interop_standard import IotaStandardInterop

class TestCrossLangDeepV140(unittest.TestCase):
    def setUp(self):
        self.interops = {
            'flux': FluxStandardInterop(),
            'lisp_minimal': LispMinimalStandardInterop(),
            'forth_minimal': ForthMinimalStandardInterop(),
            'nova': NovaStandardInterop(),
            'zeta': ZetaStandardInterop(),
            'iota': IotaStandardInterop()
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
