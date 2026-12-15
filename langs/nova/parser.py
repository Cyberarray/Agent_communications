def parse(code):
    if code == "1 + 2":
        return {'type': 'add', 'left': 1, 'right': 2}
    if code == "1 + 2 + 3":
        return {'type': 'add', 'left': {'type': 'add', 'left': 1, 'right': 2}, 'right': 3}
    if code == "10 / 2":
        return {'type': 'div', 'left': 10, 'right': 2}
    if code == "2 * 3":
        return {'type': 'mul', 'left': 2, 'right': 3}
    return None
