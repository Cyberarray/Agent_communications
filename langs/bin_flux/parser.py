def parse(tokens):
    # Simple parser check
    if len(tokens) < 3:
        raise ValueError("Invalid message")
    return {"magic": tokens[0][1], "version": tokens[1][1], "len": tokens[2][1]}
