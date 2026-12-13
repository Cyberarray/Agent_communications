import re

class Lexer:
    def __init__(self, code):
        self.code = code
        self.tokens = []
        self.pos = 0
        self.token_specification = [
            ('NUMBER',   r'\d+'),
            ('PLUS',     r'\+'),
            ('SKIP',     r'[ \t]+'),
            ('MISMATCH', r'.'),
        ]
        self.regex = '|'.join('(?P<%s>%s)' % pair for pair in self.token_specification)

    def tokenize(self):
        for mo in re.finditer(self.regex, self.code):
            kind = mo.lastgroup
            value = mo.group()
            if kind == 'NUMBER':
                self.tokens.append(('NUMBER', int(value)))
            elif kind == 'PLUS':
                self.tokens.append(('PLUS', value))
            elif kind == 'SKIP':
                continue
            elif kind == 'MISMATCH':
                raise RuntimeError(f'Unexpected character: {value}')
        return self.tokens
