import subprocess,json
from pathlib import Path
from build_data import random_case,r
from reference import solve
ROOT=Path(__file__).resolve().parents[1]
for i,(name,partial) in enumerate([('lantern','lantern_grid'),('platter','reference'),('relief','relief_heap'),('blocks','blocks_scan')],1):
 r.seed(20261203+i);d=ROOT/f'T{i}_{name}'
 for j in range(300):
  text=random_case(name);expected=solve(name,text).split()
  for exe in [name,partial]:
   p=subprocess.run([str(d/'build'/exe)],input=text,text=True,capture_output=True,timeout=30)
   assert p.returncode==0 and p.stdout.split()==expected,(name,exe,j,text,p.stdout)
 (d/'审题'/'部分程序验证.json').write_text(json.dumps({'seed':20261203+i,'cases':300,'programs':[name,partial],'result':'passed'},indent=2))
 print(name,'standard and partial: 300 passed',flush=True)
