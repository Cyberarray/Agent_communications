import unittest
from flux.interop import FluxInterop

class TestFluxDeepInteropV131(unittest.TestCase):
    def test_roundtrip_v131(self):
        data = {"intent": "compute", "payload": [1, 2, 3, 4, 5]}
        interop = FluxInterop()
        flux_repr = interop.to_flux(data)
        roundtrip = interop.from_flux(flux_repr)
        self.assertEqual(data, roundtrip)

if __name__ == '__main__':
    unittest.main()
