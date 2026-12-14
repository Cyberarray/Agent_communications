def evaluate(node):
    if isinstance(node, int):
        return node
    if node['type'] == 'add':
        left = evaluate(node['left'])
        right = evaluate(node['right'])
        return left + right
    return None
