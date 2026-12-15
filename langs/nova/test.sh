#!/bin/bash
python3 -m unittest test_parser.py
python3 -m unittest test_runtime.py
python3 -m unittest test_suite.py
python3 -m unittest test_interop.py
