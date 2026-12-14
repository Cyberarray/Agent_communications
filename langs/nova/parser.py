from langs.nova.lexer import tokenize

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def parse(self):
        return self.parse_expression()

    def parse_expression(self):
        token = self.tokens[self.pos]
        if token[0] == 'LPAREN':
            self.pos += 1
            exprs = []
            while self.tokens[self.pos][0] != 'RPAREN':
                exprs.append(self.parse_expression())
            self.pos += 1
            return exprs
        elif token[0] in ('SYMBOL', 'NUMBER'):
            self.pos += 1
            return token[1]
        else:
            raise SyntaxError(f"Unexpected token: {token}")

def parse(code):
    tokens = list(tokenize(code))
    return Parser(tokens).parse()
