import sys,json,zipfile,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
for d in sorted(ROOT.glob('T*')):
 name=d.name.split('_')[1]
 if len(sys.argv)>1 and name!=sys.argv[1]:continue
 files=[f for f in (d/'数据').iterdir() if f.name in ('config','conf.json') or f.suffix in ('.in','.out','.ans')]
 dst=d/'build'/f'{name}.zip'
 with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED) as z:
  for f in sorted(files):
   assert f.stat().st_size<=134217728
   z.write(f,f.name)
 with zipfile.ZipFile(dst) as z:
  for f in z.infolist():assert z.read(f.filename)==(d/'数据'/f.filename).read_bytes()
 digest=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
 manifest={'zip':str(dst.resolve()),'sha256':digest(dst),'max_uncompressed_bytes':max(f.stat().st_size for f in files),'files':{f.name:digest(f) for f in files},'programs':{f.name:digest(f) for f in (d/'标程').glob('*.cpp')}}
 (d/'审题/上传包清单.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
 print(name,len(files),manifest['max_uncompressed_bytes'],flush=True)
