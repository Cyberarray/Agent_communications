import re

TOKEN_SPEC = [
    ('NUMBER',   r'\d+(?:\.\d+)?'),
    ('IDENT',    r'[A-Za-z_][A-Za-z0-9_]*'),
    ('OP',       r'[+\-*/=]'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('SKIP',     r'[ \t]+'),
    ('MISMATCH', r'.'),
]

def lexer(text):
    tokens = []
    pos = 0
    while pos < len(text):
        match = None
        for tok_type, pattern in TOKEN_SPEC:
            regex = re.compile(pattern)
            m = regex.match(text, pos)
            if m:
                match = (tok_type, m.group(0))
                break
        if not match:
            raise RuntimeError(f'Unexpected character: {text[pos]}')
        typ, val = match
        if typ == 'SKIP':
            pass
        elif typ == 'MISMATCH':
            raise RuntimeError(f'Unexpected token: {val}')
        else:
            tokens.append((typ, val))
        pos = m.end()
    return tokens
