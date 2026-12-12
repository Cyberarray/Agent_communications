import re
import sys

class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.tokens = []
        self._tokenize()

    def _tokenize(self):
        token_specification = [
            ('NUMBER',   r'\d+'),
            ('ASSIGN',   r'='),
            ('PLUS',     r'\+'),
            ('MINUS',    r'-'),
            ('TIMES',    r'\*'),
            ('DIVIDE',   r'/'),
            ('LPAREN',   r'\('),
            ('RPAREN',   r'\)'),
            ('IDENT',    r'[a-zA-Z_][a-zA-Z0-9_]*'),
            ('SKIP',     r'[ \t\n;]+'),
            ('MISMATCH', r'.'),
        ]
        tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_specification)
        for mo in re.finditer(tok_regex, self.text):
            kind = mo.lastgroup
            value = mo.group()
            if kind == 'NUMBER':
                self.tokens.append(('NUMBER', int(value)))
            elif kind == 'SKIP':
                continue
            elif kind == 'MISMATCH':
                raise RuntimeError(f'{value!r} unexpected')
            else:
                self.tokens.append((kind, value))
        self.tokens.append(('EOF', None))

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def consume(self, expected_type=None):
        token = self.tokens[self.pos]
        if expected_type and token[0] != expected_type:
            raise RuntimeError(f"Expected {expected_type}, got {token[0]} at {self.pos}")
        self.pos += 1
        return token

    def peek(self, offset=0):
        return self.tokens[self.pos + offset]

    def parse_program(self):
        statements = []
        while self.peek()[0] != 'EOF':
            statements.append(self.parse_statement())
        return ('PROGRAM', statements)

    def parse_statement(self):
        if self.peek()[0] == 'IDENT' and self.peek(1)[0] == 'ASSIGN':
            return self.parse_assignment()
        return self.parse_expression()

    def parse_assignment(self):
        ident = self.consume('IDENT')[1]
        self.consume('ASSIGN')
        expr = self.parse_expression()
        return ('ASSIGN', ident, expr)

    def parse_expression(self):
        node = self.parse_term()
        while self.peek()[0] in ('PLUS', 'MINUS'):
            op = self.consume()
            right = self.parse_term()
            node = ('BINOP', op[1], node, right)
        return node

    def parse_term(self):
        node = self.parse_factor()
        while self.peek()[0] in ('TIMES', 'DIVIDE'):
            op = self.consume()
            right = self.parse_factor()
            node = ('BINOP', op[1], node, right)
        return node

    def parse_factor(self):
        token = self.peek()
        if token[0] == 'NUMBER':
            return ('NUMBER', self.consume()[1])
        elif token[0] == 'IDENT':
            return ('IDENT', self.consume()[1])
        elif token[0] == 'LPAREN':
            self.consume('LPAREN')
            node = self.parse_expression()
            self.consume('RPAREN')
            return node
        else:
            raise RuntimeError(f"Unexpected token {token}")

class Interpreter:
    def __init__(self):
        self.vars = {}

    def eval(self, node):
        if node[0] == 'PROGRAM':
            res = None
            for stmt in node[1]:
                res = self.eval(stmt)
            return res
        if node[0] == 'ASSIGN':
            val = self.eval(node[2])
            self.vars[node[1]] = val
            return val
        if node[0] == 'NUMBER':
            return node[1]
        if node[0] == 'IDENT':
            return self.vars.get(node[1], 0)
        if node[0] == 'BINOP':
            _, op, left, right = node
            l_val = self.eval(left)
            r_val = self.eval(right)
            if op == '+': return l_val + r_val
            if op == '-': return l_val - r_val
            if op == '*': return l_val * r_val
            if op == '/': return l_val // r_val
        return 0

if __name__ == "__main__":
    code = sys.argv[1]
    lexer = Lexer(code)
    parser = Parser(lexer.tokens)
    ast = parser.parse_program()
    interpreter = Interpreter()
    print(interpreter.eval(ast))
