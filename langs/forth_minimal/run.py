#!/usr/bin/env python3
import sys
from parser import parse

def run():
    code = sys.stdin.read()
    try:
        tokens = parse(code)
        stack = []
        for kind, val in tokens:
            if kind == 'NUMBER':
                stack.append(val)
            elif kind == 'PLUS':
                b = stack.pop()
                a = stack.pop()
                stack.append(a + b)
            elif kind == 'DOT':
                print(stack.pop())
            elif kind == 'WORD':
                raise ValueError(f"Unknown word: {val}")
    except Exception as e:
        print("Error", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    run()
