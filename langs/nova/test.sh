#!/bin/bash
# Positive test
echo "x := 1 + 2" | ./nova_parser.py || exit 1
# Negative test
echo "x :=" | ./nova_parser.py && exit 1
# Basic check
echo "10 * 2" | ./nova_parser.py || exit 1
