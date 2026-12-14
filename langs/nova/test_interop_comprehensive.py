import unittest
from to_flux import to_flux
from from_flux import from_flux

class TestNovaInteropComprehensive(unittest.TestCase):
    def test_roundtrip_complex(self):
        cases = [
            "(add 1 2)",
            "(sub 10 5)",
            "(mul 2 3)",
            "(div 10 2)"
        ]
        for original in cases:
            flux_repr = to_flux(original)
            nova_repr = from_flux(flux_repr)
            self.assertEqual(original, nova_repr, f"Failed roundtrip for {original}")

if __name__ == '__main__':
    unittest.main()
