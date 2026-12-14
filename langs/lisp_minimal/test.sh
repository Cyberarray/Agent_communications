#!/bin/bash
# Lisp Minimal Validation Suite
python3 langs/lisp_minimal/test.py
if [ $? -eq 0 ]; then
    echo "Lisp Minimal tests passed."
    exit 0
else
    echo "Lisp Minimal tests failed."
    exit 1
fi
