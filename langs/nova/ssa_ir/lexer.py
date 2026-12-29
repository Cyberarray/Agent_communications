import re

TOKENS = [
    ('OP', r'ADD|SUB|MUL|DIV'),
    ('REG', r'r[0-9]+'),
    ('IMM', r'[0-9]+'),
    ('LABEL', r'[a-zA-Z_][a-zA-Z0-9_]*:'),
    ('NEWLINE', r'\n'),
    ('SKIP', r'[ \t]+'),
]

def tokenize(code):
    tokens = []
    for line in code.splitlines():
        for token_type, pattern in TOKENS:
            for match in re.finditer(pattern, line):
                tokens.append((token_type, match.group()))
    return tokens
