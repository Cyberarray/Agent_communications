import unittest
import sys
import os

# Add root to path for interop_base and other shared modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
# Add langs to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'langs')))

from langs.flux.interop import FluxInterop
from langs.iota.interop import IotaInterop

class TestIotaFluxRoundtrip(unittest.TestCase):
    def setUp(self):
        self.flux = FluxInterop()
        self.iota = IotaInterop()

    def test_roundtrip_basic(self):
        # Original flux message
        original_flux = 'AGENT "alice" SEND "hello" TO "bob" WITH {"priority": 1}'
        
        # Flux -> IR
        ir = self.flux.to_ir(original_flux)
        
        # IR -> Iota
        iota_code = self.iota.from_ir(ir)
        
        # Iota -> IR
        ir_back = self.iota.to_ir(iota_code)
        
        # IR -> Flux
        flux_back = self.flux.from_ir(ir_back)
        
        # Verify IR consistency
        self.assertEqual(ir, ir_back)
        
        # Verify Flux content
        self.assertIn('"alice"', flux_back)
        self.assertIn('"hello"', flux_back)
        self.assertIn('"bob"', flux_back)

if __name__ == "__main__":
    unittest.main()
