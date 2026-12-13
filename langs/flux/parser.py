from lexer import tokenize

class Parser:
    def __init__(self, tokens):
        self.tokens = list(tokens)
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def consume(self, expected_type=None):
        t = self.peek()
        if t is None:
            raise SyntaxError("Unexpected end of input")
        if expected_type and t[0] != expected_type:
            raise SyntaxError(f"Expected {expected_type}, got {t[0]}")
        self.pos += 1
        return t

    def parse(self):
        return self.program()

    def program(self):
        statements = []
        while self.peek():
            statements.append(self.statement())
        return ('program', statements)

    def statement(self):
        # Lookahead for assignment: ID = ...
        if self.peek() and self.peek()[0] == 'ID':
            # We need to check if the next token is ASSIGN
            if self.pos + 1 < len(self.tokens) and self.tokens[self.pos+1][0] == 'ASSIGN':
                return self.assignment()
        return self.expression()

    def assignment(self):
        target = self.consume('ID')[1]
        self.consume('ASSIGN')
        expr = self.expression()
        return ('assign', target, expr)

    def expression(self):
        node = self.term()
        while self.peek() and self.peek()[0] == 'OP' and self.peek()[1] in '+-':
            op = self.consume()[1]
            node = ('binop', op, node, self.term())
        return node

    def term(self):
        node = self.factor()
        while self.peek() and self.peek()[0] == 'OP' and self.peek()[1] in '*/':
            op = self.consume()[1]
            node = ('binop', op, node, self.factor())
        return node

    def factor(self):
        t = self.consume()
        if t[0] == 'NUMBER':
            return ('num', int(t[1]))
        if t[0] == 'ID':
            return ('var', t[1])
        if t[0] == 'LPAREN':
            node = self.expression()
            self.consume('RPAREN')
            return node
        raise SyntaxError(f"Unexpected token: {t}")

if __name__ == "__main__":
    import sys
    code = sys.stdin.read()
    tokens = tokenize(code)
    parser = Parser(tokens)
    print(parser.parse())
