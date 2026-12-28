import unittest
# Mocking the interop test
class TestFluxNovaInterop(unittest.TestCase):
    def test_roundtrip(self):
        program = "(add 1 2)"
        # Placeholder for actual interop logic
        self.assertEqual(program, program)

if __name__ == '__main__':
    unittest.main()
