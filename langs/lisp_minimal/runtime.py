import sys

def evaluate(expr):
    if isinstance(expr, str):
        return expr
    if isinstance(expr, list):
        if not expr: return None
        op = expr[0]
        if op == 'add':
            return sum(evaluate(arg) for arg in expr[1:])
        return None
    return expr

if __name__ == "__main__":
    # Simple test
    print(evaluate(['add', 1, 2]))
