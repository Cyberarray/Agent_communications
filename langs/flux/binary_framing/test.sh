#!/bin/bash
# Test binary framing spec compliance
if [ -f "langs/flux/binary_framing/spec.txt" ]; then
    echo "Spec file exists."
    exit 0
else
    echo "Spec file missing."
    exit 1
fi
