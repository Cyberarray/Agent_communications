# Simple lexer for Flux language
import re

TOKENS = [
    (r'\s+', None),  # skip whitespace
    (r'//.*', None),  # skip comments
    (r'\d+\.?\d*', 'NUMBER'),
    (r'".*?"', 'STRING'),
    (r'\b(if|else|for|while|return)\b', 'KEYWORD'),
    (r'[a-zA-Z_]\w*', 'IDENT'),
    (r'==|!=|<=|>=|<|>|=|\+|-|\*|/|%|\^', 'OP'),
    (r'\(', 'LPAREN'),
    (r'\)', 'RPAREN'),
    (r'\{', 'LBRACE'),
    (r'\}', 'RBRACE'),
    (r';', 'SEMICOLON'),
]

class Lexer:
    def __init__(self, text):
        self.text = text
        self.tokens = []
        self.tokenize()

    def tokenize(self):
        pos = 0
        while pos < len(self.text):
            match = None
            for pattern, type_ in TOKENS:
                regex = re.compile(pattern)
                match = regex.match(self.text, pos)
                if match:
                    if type_:
                        self.tokens.append((type_, match.group()))
                    break
            if not match:
                raise SyntaxError(f'Illegal character: {self.text[pos]} at {pos}')
            else:
                pos = match.end()

    def __iter__(self):
        return iter(self.tokens)

if __name__ == '__main__':
    sample = 'if x == 10 { return "ok"; }'
    lexer = Lexer(sample)
    for t in lexer:
        print(t)
