import re
def tokenize(code):
    tokens = re.findall(r'\(|\)|[a-zA-Z_][a-zA-Z0-9_]*|[0-9]+', code)
    return tokens
