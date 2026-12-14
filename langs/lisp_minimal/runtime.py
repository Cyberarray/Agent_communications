import sys

def evaluate(expression):
    if isinstance(expression, (int, float)):
        return expression
    if isinstance(expression, str):
        return expression
    if isinstance(expression, list):
        if not expression:
            return None
        op = expression[0]
        if op == 'quote':
            return expression[1]
        if op == '+':
            return sum(evaluate(arg) for arg in expression[1:])
        return expression
    return expression

if __name__ == "__main__":
    # Test case: (+ 1 2)
    print(evaluate(['+', 1, 2]))
