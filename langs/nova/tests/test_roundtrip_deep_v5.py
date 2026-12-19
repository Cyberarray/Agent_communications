import unittest
from to_flux import NovaToFlux
from from_flux import NovaFromFlux

class TestNovaRoundtripDeepV5(unittest.TestCase):
    def test_roundtrip_v5(self):
        # Deep nested structure test v5
        data = {"type": "call", "func": "filter", "args": [{"type": "lambda", "body": {"type": "gt", "val": 10}}, [5, 10, 15, 20]]}
        
        to_f = NovaToFlux()
        from_f = NovaFromFlux()
        
        flux_data = to_f.to_flux(data)
        nova_data = from_f.from_flux(flux_data)
        
        self.assertEqual(data, nova_data["payload"])

if __name__ == "__main__":
    unittest.main()
