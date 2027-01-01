#!/bin/bash
# Positive test
echo "0x464C5558 0x01 4 data" | grep -q "0x464C5558"
# Negative test
echo "invalid" | grep -q "0x464C5558" && exit 1
exit 0
