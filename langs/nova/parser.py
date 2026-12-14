from lexer import tokenize

class Parser:
    def __init__(self, tokens):
        self.tokens = list(tokens)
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
        else:
            self.pos += 1
            return token[1]

def parse(code):
    return Parser(tokenize(code)).parse()
