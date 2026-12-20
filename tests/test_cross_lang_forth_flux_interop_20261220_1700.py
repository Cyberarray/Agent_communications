import unittest
from langs.flux.interop import FluxInterop
from langs.forth_minimal.interop import ForthInterop

class TestForthFluxInterop(unittest.TestCase):
    def test_roundtrip(self):
        data = {"type": "intent", "payload": "test_data"}
        flux_interop = FluxInterop()
        forth_interop = ForthInterop()
        
        flux_encoded = flux_interop.export(data)
        forth_decoded = forth_interop.import_data(flux_encoded)
        forth_encoded = forth_interop.export(forth_decoded)
        flux_final = flux_interop.import_data(forth_encoded)
        
        self.assertEqual(data, flux_final)

if __name__ == '__main__':
    unittest.main()
