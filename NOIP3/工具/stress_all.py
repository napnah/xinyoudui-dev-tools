import subprocess,json
from pathlib import Path
from build_data import random_case,r
from reference import solve
ROOT=Path(__file__).resolve().parents[1]
for i,name in enumerate(['lantern','platter','relief','blocks'],1):
 r.seed(20261211+i);d=ROOT/f'T{i}_{name}';progs=[x.stem for x in (d/'标程').glob('*.cpp') if not x.stem.endswith('_special') and '_wrong_' not in x.stem]
 for j in range(150):
  text=random_case(name);want=solve(name,text).split()
  for exe in progs:
   binary='reference' if exe=='platter_reference' else exe
   p=subprocess.run([str(d/'build'/binary)],input=text,text=True,capture_output=True,timeout=30)
   assert p.returncode==0 and p.stdout.split()==want,(name,exe,j,text,p.stdout,want)
 (d/'审题/全做法对拍.json').write_text(json.dumps({'seed':20261211+i,'cases':150,'programs':progs,'result':'passed'},indent=2))
 print(name,'all variants passed',flush=True)
