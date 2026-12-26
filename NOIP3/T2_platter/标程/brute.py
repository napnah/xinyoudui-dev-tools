import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"工具"))
from reference import solve
print(solve("platter",sys.stdin.read()),end="")
