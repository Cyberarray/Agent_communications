# Finalized runtime implementation
import sys

def evaluate(expression):
    # Minimal evaluator for lisp_minimal
    if isinstance(expression, str):
        return expression
    if isinstance(expression, list):
        if not expression:
            return None
        op = expression[0]
        if op == 'quote':
            return expression[1]
        return expression
    return expression

if __name__ == "__main__":
    print(evaluate(['quote', 'hello']))
