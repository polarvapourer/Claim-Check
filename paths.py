# @Author: Ibrahim Bashir
# @Date: 17 December 2026
# @Version: 1.0.0

# One place that decides where questions.json and the data folder live.

import sys
from pathlib import Path

# When the program is packed into an .exe, "sys.frozen" is set and the files
# live next to the .exe. When you run the plain scripts, they live next to the scripts.
if getattr(sys, "frozen", False):
    APP_DIR = Path(sys.executable).parent
else:
    APP_DIR = Path(__file__).parent
