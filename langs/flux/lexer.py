# Simple lexer for flux language
import re

TOKEN_SPECIFICATION = [
    ('NUMBER',   r'\d+'),
    ('ID',       r'[A-Za-z_][A-Za-z0-9_]*'),
    ('ASSIGN',   r'='),
    ('PLUS',     r'\+'),
    ('MINUS',    r'-'),
    ('TIMES',    r'\*'),
    ('DIVIDE',   r'/'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('SKIP',     r'[ \t]+'),
    ('NEWLINE',  r'\n'),
    ('MISMATCH', r'.'),
]

TOKENS = [(name, re.compile(pattern)) for name, pattern in TOKEN_SPECIFICATION]

class Token:
    def __init__(self, type_, value, line, column):
        self.type = type_
        self.value = value
        self.line = line
        self.column = column
    def __repr__(self):
        return f'Token({self.type}, {self.value!r}, {self.line}, {self.column})'


def lex(code):
    line_num = 1
    line_start = 0
    tokens = []
    pos = 0
    while pos < len(code):
        match = None
        for tok_type, pattern in TOKENS:
            match = pattern.match(code, pos)
            if match:
                text = match.group(0)
                if tok_type == 'NEWLINE':
                    line_num += 1
                    line_start = match.end()
                elif tok_type == 'SKIP':
                    pass
                elif tok_type == 'MISMATCH':
                    raise RuntimeError(f'Unexpected character {text!r} at line {line_num}')
                else:
                    column = match.start() - line_start + 1
                    tokens.append(Token(tok_type, text, line_num, column))
                pos = match.end()
                break
        if not match:
            raise RuntimeError(f'Illegal character at position {pos}')
    return tokens

if __name__ == '__main__':
    code = 'x = 3 + 4 * (2 - 1)\n'
    for t in lex(code):
        print(t)
