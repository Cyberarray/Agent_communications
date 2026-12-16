import unittest
from to_flux import to_flux

class TestInterop(unittest.TestCase):
    def test_to_flux(self):
        self.assertEqual(to_flux("1 + 2"), "(flux:iota_bridge 1 + 2)")

if __name__ == "__main__":
    unittest.main()
