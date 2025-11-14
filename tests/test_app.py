import sys
import os
# ✅ Add the project root to Python's module path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(_file_), '..')))
from app import add
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0