# Finalized runtime implementation
import sys

def evaluate(expression):
    # Minimal evaluator for lisp_minimal
    if isinstance(expression, int):
        return expression
    if isinstance(expression, str):
        return expression
    if isinstance(expression, list):
        if not expression:
            return None
        op = expression[0]
        if op == 'quote':
            return expression[1]
        if op == 'add':
            return sum(evaluate(arg) for arg in expression[1:])
        return expression
    return expression

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Simple eval loop for testing
        import ast
        print(evaluate(ast.literal_eval(sys.argv[1])))
    else:
        print(evaluate(['quote', 'hello']))
