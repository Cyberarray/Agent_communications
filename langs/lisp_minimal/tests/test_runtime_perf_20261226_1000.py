import unittest
from runtime import benchmark_execution

class TestRuntimePerf(unittest.TestCase):
    def test_perf(self):
        duration = benchmark_execution("(+ 1 2)")
        self.assertLess(duration, 0.1)

if __name__ == '__main__':
    unittest.main()
