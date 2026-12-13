import re

TOKEN_SPEC = [
    ('NUMBER',   r'\d+'),
    ('SYMBOL',   r'[a-zA-Z_][a-zA-Z0-9_]*'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('SKIP',     r'\s+'),
]

def tokenize(code):
    regex = '|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPEC)
    for mo in re.finditer(regex, code):
        kind = mo.lastgroup
        if kind == 'SKIP': continue
        yield (kind, mo.group(kind))
