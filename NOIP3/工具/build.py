import subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for d in sorted(root.glob('T*')):
 (d/'build').mkdir(exist_ok=True)
 for src in (d/'标程').glob('*.cpp'):
  target=d/'build'/('reference' if src.stem=='platter_reference' else src.stem)
  subprocess.run(['c++','-std=c++17','-O2','-DNOIP3_STDIO','-Wall','-Wextra',str(src),'-o',str(target)],check=True)
subprocess.run(['c++','-std=c++17','-O2','-DNOIP3_STDIO','-Wall','-Wextra',str(root/'工具/checker.cpp'),'-o',str(root/'工具/checker')],check=True)
print('all C++ sources compiled')
