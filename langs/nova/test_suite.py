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
        flux_repr = to_flux(parse(code))
        # to_flux returns a dict, so we need to dump it to JSON string
        nova_repr = from_flux(json.dumps(flux_repr))
        # Assuming from_flux returns the code string, we need to parse it again
        result = evaluate(parse(nova_repr))
        self.assertEqual(result, 3)

if __name__ == '__main__':
    unittest.main()
