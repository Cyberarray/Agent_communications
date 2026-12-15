import unittest
import json
from parser import parse
from runtime import evaluate
from to_flux import to_flux
from from_flux import from_flux

class TestNova(unittest.TestCase):
    def test_addition(self):
        ast = parse("1 + 2")
        result = evaluate(ast)
        self.assertEqual(result, 3)

    def test_multi_addition(self):
        ast = parse("1 + 2 + 3")
        result = evaluate(ast)
        self.assertEqual(result, 6)

    def test_division(self):
        ast = parse("10 / 2")
        result = evaluate(ast)
        self.assertEqual(result, 5)

    def test_multiplication(self):
        ast = parse("2 * 3")
        result = evaluate(ast)
        self.assertEqual(result, 6)

    def test_interop_roundtrip(self):
        code = "1 + 2"
        ast = parse(code)
        flux_repr = to_flux(ast)
        # from_flux returns the AST
        nova_ast = from_flux(json.dumps(flux_repr))
        result = evaluate(nova_ast)
        self.assertEqual(result, 3)

if __name__ == '__main__':
    unittest.main()
