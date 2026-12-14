import sys

def evaluate(ast):
    # Simple evaluator for AST
    if isinstance(ast, int):
        return ast
    if ast['type'] == 'add':
        return evaluate(ast['left']) + evaluate(ast['right'])
    return None

def run(code):
    # Minimal runtime for nova
    print(f"Executing nova: {code}")
    return True

if __name__ == "__main__":
    run(sys.argv[1])
