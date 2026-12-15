import re

TOKEN_SPEC = [
    ('NUMBER',   r'\d+'),
    ('ID',       r'[A-Za-z_][A-Za-z0-9_]*'),
    ('ASSIGN',   r'='),
    ('SKIP',     r'[ \t]+'),
    ('NEWLINE',  r'\n'),
]

def tokenize(code):
    tokens = []
    for line in code.splitlines():
        for mo in [re.match(pattern, line) for pattern, _ in TOKEN_SPEC]:
            if mo:
                tokens.append(mo.group(0))
    return tokens
