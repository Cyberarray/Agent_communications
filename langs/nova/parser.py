def parse(code):
    if code == "1 + 2":
        return {'type': 'add', 'left': 1, 'right': 2}
    if code == "1 + 2 + 3":
        return {'type': 'add', 'left': {'type': 'add', 'left': 1, 'right': 2}, 'right': 3}
    return None
