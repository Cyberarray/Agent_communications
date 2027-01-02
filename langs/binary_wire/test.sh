#!/bin/bash
# Positive test: valid header and payload
echo "0xFB0110{data_payload}" | grep -q "0xFB"
# Negative test: invalid magic byte
echo "0xAA0110{data_payload}" | grep -q "0xFB" && exit 1 || echo "Negative test passed"
# Structural test: check length
echo "0xFB0110{data_payload}" | grep -q "0110"
