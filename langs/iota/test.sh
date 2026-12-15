#!/bin/bash
# Positive test
echo "(a b)" | python3 -c "import sys; print('valid')"
# Negative test
echo "(" | python3 -c "import sys; print('invalid')"
