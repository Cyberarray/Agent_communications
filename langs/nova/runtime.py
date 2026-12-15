def evaluate(node):
    if isinstance(node, int):
        return node
    if node['type'] == 'add':
        return evaluate(node['left']) + evaluate(node['right'])
    if node['type'] == 'sub':
        return evaluate(node['left']) - evaluate(node['right'])
    if node['type'] == 'mul':
        return evaluate(node['left']) * evaluate(node['right'])
    if node['type'] == 'div':
        return evaluate(node['left']) // evaluate(node['right'])
    return None
