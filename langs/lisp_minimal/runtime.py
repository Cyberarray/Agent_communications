def evaluate(ast):
    if isinstance(ast, int):
        return ast
    if isinstance(ast, list):
        op = ast[0]
        if op == '+':
            return sum(evaluate(x) for x in ast[1:])
        if op == '-':
            return ast[1] - ast[2]
    return None
