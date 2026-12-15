import unittest
from .parser import parse
from .runtime import evaluate

class TestNova(unittest.TestCase):
    def test_addition(self):
        ast = parse("1 + 2")
        result = evaluate(ast)
        self.assertEqual(result, 3)

    def test_multi_addition(self):
        # Assuming parser supports chain addition
        ast = parse("1 + 2 + 3")
        result = evaluate(ast)
        self.assertEqual(result, 6)

    def test_division(self):
        ast = parse("10 / 2")
        result = evaluate(ast)
        self.assertEqual(result, 5)

if __name__ == '__main__':
    unittest.main()

from .to_flux import to_flux
from .from_flux import from_flux

class TestNovaInterop(unittest.TestCase):
    def test_roundtrip_simple(self):
        original = "(add 1 2)"
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)

    def test_roundtrip_nested(self):
        original = "(add 1 (mul 2 3))"
        flux_repr = to_flux(original)
        nova_repr = from_flux(flux_repr)
        self.assertEqual(original, nova_repr)
