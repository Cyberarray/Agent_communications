import unittest
import sys
import os

# Add the root directory to sys.path to import language modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from langs.iota.interop import IotaInterop
from langs.flux.interop import FluxInterop

class TestIotaFluxDeepInterop(unittest.TestCase):
    def setUp(self):
        self.iota = IotaInterop()
        self.flux = FluxInterop()

    def test_complex_message_roundtrip(self):
        # Define a complex message in Flux
        flux_code = 'AGENT "bot1" SEND "deep_test" TO "bot2" WITH {"key": "value", "nested": {"a": 1}}'
        
        # Flux -> IR
        ir = self.flux.to_ir(flux_code)
        
        # IR -> Iota
        iota_code = self.iota.from_ir(ir)
        
        # Iota -> IR
        ir_back = self.iota.to_ir(iota_code)
        
        # IR -> Flux
        flux_code_back = self.flux.from_ir(ir_back)
        
        # Verify consistency (at least the IRs should match in essence)
        self.assertEqual(ir['agent'], ir_back['agent'])
        self.assertEqual(ir['intent'], ir_back['intent'])
        self.assertEqual(ir['target'], ir_back['target'])
        self.assertEqual(ir['payload'], ir_back['payload'])

if __name__ == '__main__':
    unittest.main()
