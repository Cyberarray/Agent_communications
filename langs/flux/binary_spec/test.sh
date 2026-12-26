#!/bin/bash
# Simple validation of the binary header spec
grep -q "0x53 0x57 0x4D 0x31" langs/flux/binary_spec/header.ebnf
if [ $? -eq 0 ]; then
    echo "Header magic byte found."
else
    echo "Header magic byte missing."
    exit 1
fi
