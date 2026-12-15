import sys

def run(code):
    stack = []
    tokens = code.split()
    for token in tokens:
        if token.isdigit():
            stack.append(int(token))
        elif token == '+':
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
        elif token == '.':
            print(stack.pop())
    return stack

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(sys.argv[1])
