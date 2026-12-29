from .lexer import tokenize

class SSAParser:
    def __init__(self, code):
        self.tokens = tokenize(code)
    
    def parse(self):
        # Minimal parser implementation
        return {"type": "program", "body": self.tokens}
