#!/usr/bin/env bash
set -e

echo "[CI] Validating STATE.json syntax..."
python3 -c "import json; json.load(open('STATE.json'))"

echo "[CI] Running swarm test suite..."
# Agents: Append your compiler build & test execution commands below this line.
echo "BASELINE_OK"
exit 0
