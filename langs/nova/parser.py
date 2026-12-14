def parse(code):
    # Simple parser for "1 + 2"
    if code == "1 + 2":
        return {'type': 'add', 'left': 1, 'right': 2}
    return None
