#!/usr/bin/env python3
"""Earth's drawings are on the parent site's wall now (../wall.html#earth); wall.html here only forwards. This rebuilds both."""
import os, subprocess, sys
sys.exit(subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kit", "build.py")]).returncode)
