import sys
from pathlib import Path

# Make the project root importable (main.py, src/) during tests.
ROOT = Path(__file__).parent
for path in (ROOT, ROOT / "src"):
    p = str(path)
    if p not in sys.path:
        sys.path.insert(0, p)
