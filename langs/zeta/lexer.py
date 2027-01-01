import re

TOKEN_SPEC = [
    ('OPCODE', r'LOAD|STORE|ADD|SUB|SEND'),
    ('REGISTER', r'%\w+'),
    ('CONSTANT', r'\d+'),
    ('LABEL', r'\w+:'),
    ('WS', r'\s+'),
]

def tokenize(code):
    tokens = []
    for mo in re.finditer('|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_SPEC), code):
        kind = mo.lastgroup
        if kind != 'WS':
            tokens.append((kind, mo.group()))
    return tokens
