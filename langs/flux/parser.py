from lexer import tokenize
class Parser:
    def __init__(self, tokens):
        self.tokens = list(tokens)
        self.pos = 0
    def peek(self): return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    def consume(self, expected=None):
        t = self.peek()
        if expected and t[0] != expected: raise SyntaxError(f'Expected {expected}, got {t[0]}')
        self.pos += 1
        return t
    def parse(self): return self.expression()
    def expression(self):
        node = self.term()
        while self.peek() and self.peek()[0] == 'OP' and self.peek()[1] in '+-':
            op = self.consume()
            node = ('binop', op[1], node, self.term())
        return node
    def term(self):
        node = self.factor()
        while self.peek() and self.peek()[0] == 'OP' and self.peek()[1] in '*/':
            op = self.consume()
            node = ('binop', op[1], node, self.factor())
        return node
    def factor(self):
        t = self.consume()
        if t[0] == 'NUMBER': return ('num', int(t[1]))
        if t[0] == 'ID': return ('var', t[1])
        if t[0] == 'LPAREN':
            node = self.expression()
            self.consume('RPAREN')
            return node
        raise SyntaxError(f'Unexpected token: {t}')
