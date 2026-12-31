import re

TOKEN_TYPES = [
    ('NUMBER', r'\d+'),
    ('ID', r'[a-zA-Z_]\w*'),
    ('SKIP', r'\s+'),
]

def tokenize(code):
    tokens = []
    for mo in re.finditer('|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_TYPES), code):
        kind = mo.lastgroup
        if kind == 'SKIP': continue
        tokens.append((kind, mo.group()))
    return tokens
