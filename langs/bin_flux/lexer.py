import re

TOKEN_TYPES = [
    ('MAGIC', r'0xBF'),
    ('VERSION', r'0x01'),
    ('NUMBER', r'\d+'),
    ('DATA', r'[a-zA-Z]+'),
]

def lex(code):
    tokens = []
    for type, pattern in TOKEN_TYPES:
        for match in re.finditer(pattern, code):
            tokens.append((type, match.group()))
    return tokens
