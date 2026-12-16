class ZetaRuntime:
    def __init__(self):
        self.env = {}

    def eval(self, node):
        if isinstance(node, int):
            return node
        if isinstance(node, str):
            return self.env.get(node, node)
        if isinstance(node, list):
            op = node[0]
            if op == 'set':
                self.env[node[1]] = self.eval(node[2])
                return self.env[node[1]]
            if op == 'add':
                return self.eval(node[1]) + self.eval(node[2])
            if op == 'mul':
                return self.eval(node[1]) * self.eval(node[2])
            return [self.eval(x) for x in node]
        return node
