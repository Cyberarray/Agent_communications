#!/bin/bash
# Nova test suite runner
python3 -m unittest langs/nova/test_parser.py
python3 -m unittest langs/nova/test_runtime.py
python3 langs/nova/test_suite.py
