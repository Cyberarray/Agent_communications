import re
def tokenize(code):
    tokens = []
    token_specification = [
        ('NUMBER',   r'\d+'),
        ('ID',       r'[a-zA-Z_][a-zA-Z0-9_]*'),
        ('ASSIGN',   r'='),
        ('OP',       r'[+\-*/]'),
        ('LPAREN',   r'\('),
        ('RPAREN',   r'\)'),
        ('SKIP',     r'[ \t]+'),
        ('MISMATCH', r'.'),
    ]
    tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
    for mo in re.finditer(tok_regex, code):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'SKIP': continue
        elif kind == 'MISMATCH': raise RuntimeError(f'Unexpected character: {value}')
        tokens.append((kind, value))
    return tokens
