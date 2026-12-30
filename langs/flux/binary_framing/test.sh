#!/bin/bash
# Basic validation of binary framing spec
if [ -f langs/flux/binary_framing/spec.txt ]; then
    echo "Spec exists."
    exit 0
else
    echo "Spec missing."
    exit 1
fi
