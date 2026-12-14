import sys
import json

def evaluate(node):
    if isinstance(node, (int, float)):
        return node
    if node['type'] == 'number':
        return node['value']
    if node['type'] == 'add':
        return evaluate(node['left']) + evaluate(node['right'])
    if node['type'] == 'sub':
        return evaluate(node['left']) - evaluate(node['right'])
    raise ValueError(f"Unknown node type: {node['type']}")

def run(ast_json):
    try:
        ast = json.loads(ast_json)
        result = evaluate(ast)
        print(result)
        return True
    except Exception as e:
        print(f"Runtime Error: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(sys.argv[1])
