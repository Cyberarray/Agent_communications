def parse(tokens):
    ast = []
    for kind, value in tokens:
        ast.append({'type': kind, 'value': value})
    return ast
