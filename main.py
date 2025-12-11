#!/usr/bin/env python3
"""
PyLite Transpiler - Main entry point
A simplified programming language that transpiles to Python
"""
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from pylite.cli import main

if __name__ == '__main__':
    main()
