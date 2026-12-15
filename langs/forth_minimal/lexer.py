import re

TOKEN_SPEC = [
    ('NUMBER',   r'\d+'),
    ('PLUS',     r'\+'),
    ('DOT',      r'\.'),
    ('WORD',     r'[a-z]+'),
    ('SKIP',     r'[ \t\n]+'),
    ('MISMATCH', r'.'),
]

def tokenize(code):
    tokens = []
    regex = '|'.join('(?P<%s>%s)' % pair for pair in TOKEN_SPEC)
    for mo in re.finditer(regex, code):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'NUMBER':
            tokens.append(('NUMBER', int(value)))
        elif kind == 'PLUS':
            tokens.append(('PLUS', '+'))
        elif kind == 'DOT':
            tokens.append(('DOT', '.'))
        elif kind == 'WORD':
            tokens.append(('WORD', value))
        elif kind == 'SKIP':
            continue
        else:
            raise SyntaxError(f'Unexpected character: {value}')
    return tokens
