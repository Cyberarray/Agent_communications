def parse(tokens):
    if not tokens:
        return None
    token = tokens.pop(0)
    if token == '(':
        lst = []
        while tokens and tokens[0] != ')':
            lst.append(parse(tokens))
        if tokens:
            tokens.pop(0) # remove ')'
        return lst
    return token
