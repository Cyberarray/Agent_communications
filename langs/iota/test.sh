#!/bin/bash
python3 -c "from runtime import run; assert 'iota_runtime_exec' in run('test')"
echo "Iota runtime test passed"
