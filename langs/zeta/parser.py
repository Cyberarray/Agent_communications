from lexer import tokenize

def parse(code):
    tokens = tokenize(code)
    # Simple parser: ID ASSIGN NUMBER
    if len(tokens) != 3:
        raise ValueError("Invalid syntax")
    return {"type": "assignment", "var": tokens[0][1], "val": tokens[2][1]}
