import re
tokens = [
    ('IDENT', r'[a-zA-Z_][a-zA-Z0-9_]*'),
    ('NUMBER', r'\d+'),
    ('ASSIGN', r'='),
    ('SKIP', r'[ \t]+'),
]
def tokenize(code):
    # Minimal lexer implementation
    return []
