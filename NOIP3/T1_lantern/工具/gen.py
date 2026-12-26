import subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[2]
raise SystemExit(subprocess.call([sys.executable,str(root/"工具"/"build_data.py"),"lantern"]))
