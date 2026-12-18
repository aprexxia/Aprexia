#!/usr/bin/env python3
"""Run the apx CLI without installing: `python apx.py build`."""
import sys
from apx.cli import main

sys.exit(main())
