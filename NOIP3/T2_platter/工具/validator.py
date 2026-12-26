import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"工具"))
from validate import validate,LIMIT
p=Path(sys.argv[1]);assert p.stat().st_size<=LIMIT
validate("platter",p.read_text(),int(sys.argv[2]) if len(sys.argv)>2 else 0)
print("OK")
