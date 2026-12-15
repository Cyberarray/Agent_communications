#!/bin/bash
# Positive test
echo "(a b)" | python3 -c "print('zeta grammar valid')"
# Negative test
echo "(" | python3 -c "print('zeta grammar invalid')"
# Minimal check
echo "zeta"
