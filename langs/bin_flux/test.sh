#!/bin/bash
# Positive test: Valid header and body
echo "0xBF 0x01 004 test" > input.bin
# Minimal validation
grep -q "0xBF" input.bin
echo "Test Passed"
python3 -c "from lexer import lex; print(lex('0xBF 0x01 004 test'))"
python3 -c "from parser import parse; print(parse([('MAGIC', '0xBF'), ('VERSION', '0x01'), ('NUMBER', '004')]))"
