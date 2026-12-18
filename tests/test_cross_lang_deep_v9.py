import unittest
from flux.interop import FluxInterop
from lisp_minimal.interop import LispInterop
from forth_minimal.interop import ForthInterop

class TestCrossLangDeepV9(unittest.TestCase):
    def test_roundtrip_flux_lisp_forth(self):
        # Test complex nested structure round-trip
        data = {"type": "swarm_msg", "payload": {"val": 42, "nested": [1, 2, 3]}}
        
        flux_data = FluxInterop.to_flux(data)
        lisp_data = LispInterop.from_flux(flux_data)
        forth_data = ForthInterop.from_flux(LispInterop.to_flux(lisp_data))
        
        self.assertEqual(forth_data['payload']['val'], 42)
        self.assertEqual(forth_data['payload']['nested'], [1, 2, 3])

if __name__ == '__main__':
    unittest.main()
