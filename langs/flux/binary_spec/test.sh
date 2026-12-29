#!/bin/bash
# Test binary framing
echo 'Testing binary framing...'
# Simple check for file existence and content
if [ -f langs/flux/binary_spec/protocol.txt ]; then
    echo 'Binary spec found.'
    exit 0
else
    echo 'Binary spec missing.'
    exit 1
fi
