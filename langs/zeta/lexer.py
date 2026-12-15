import re

TOKEN_SPEC = [
    ('NUMBER',   r'\d+'),
    ('ID',       r'[A-Za-z_][A-Za-z0-9_]*'),
    ('ASSIGN',   r':='),
    ('SKIP',     r'[ \t]+'),
    ('MISMATCH', r'.'),
]

def tokenize(code):
    tokens = []
    regex = '|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPEC)
    for mo in re.finditer(regex, code):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'SKIP': continue
        elif kind == 'MISMATCH': raise RuntimeError(f'Unexpected character: {value}')
        tokens.append((kind, value))
    return tokens
