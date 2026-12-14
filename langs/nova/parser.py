from lexer import tokenize

class Parser:
    def __init__(self, code):
        self.tokens = list(tokenize(code))
        self.pos = 0

    def parse(self):
        return self.expression()

    def expression(self):
        token = self.tokens[self.pos]
        if token[0] == 'LPAREN':
            self.pos += 1
            exprs = []
            while self.tokens[self.pos][0] != 'RPAREN':
                exprs.append(self.expression())
            self.pos += 1
            return exprs
        else:
            self.pos += 1
            return token[1]

def parse(code):
    return Parser(code).parse()
