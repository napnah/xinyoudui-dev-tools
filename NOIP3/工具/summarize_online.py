"""Parse saved, visible platform results; never substitute local timing."""
import re,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
PROGRAMS={
 'lantern':{'grid':'lantern_grid','hybrid':'lantern_hybrid','quadratic':'lantern_quadratic','timestamp':'lantern_timestamp'},
 'platter':{'count-dp':'platter_count','difference-naive':'platter_reference','enumeration':'platter_enum','split':'platter_split','window-dp':'platter_window'},
 'relief':{'divide-special':'relief_divide_special','heap-special':'relief_heap_special','kruskal':'relief_kruskal','special':'relief_special','subset':'relief_subset','wrong-a':'relief_wrong_a'},
 'blocks':{'lookup':'blocks_lookup','plain':'blocks_plain','scan':'blocks_scan'}}
for d in sorted(ROOT.glob('T*')):
 folder=d/'审题/线上'
 if not folder.exists():continue
 manifest=json.loads((d/'审题/上传包清单.json').read_text())
 name=d.name.split('_',1)[1]
 ids_path=folder/'提交编号.json'
 ids=json.loads(ids_path.read_text()) if ids_path.exists() else []
 rows=[]
 for path in sorted(folder.glob('*.txt')):
  if path.stem=='current' or 'probe' in path.stem or path.stem.startswith('samples-'):continue
  s=path.read_text();matches=re.findall(r'> test (\d+): time: (-?\d+)ms, memory: (-?\d+)kb, points: (\d+), status: ([A-Za-z ]+)',s)
  if len(matches)!=20:continue
  cases=[dict(point=int(i),ms=int(t),kb=int(m),points=int(p),status=st.strip()) for i,t,m,p,st in matches]
  assert sorted(c['point'] for c in cases)==list(range(1,21))
  score=sum(c['points'] for c in cases)
  src=(name if path.stem.startswith('std') else PROGRAMS[name].get(path.stem,''))+'.cpp'
  rows.append(dict(label=path.stem,program=src,program_sha256=manifest['programs'].get(src),submission_ids=[x['id'] for x in ids if path.name in x['files']],score=score,passed=[c['point'] for c in cases if c['status']=='Accepted'],max_ms=max(c['ms'] for c in cases),max_kb=max(c['kb'] for c in cases),cases=cases,evidence=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
 report={'data_manifest':'../上传包清单.json','records':rows,'source':'平台验题页与提交列表的可见逐点结果','submission_id_note':'通过完整逐点结果匹配提交列表详情；见提交编号.json。'}
 (folder/'结果汇总.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
 lines=['# 平台实际得分','', '| 程序记录 | 得分 | 通过点 | 通过点最慢用时 |','| --- | ---: | --- | ---: |']
 for r in rows:lines.append(f"| {r['label']} | {r['score']} | {','.join(map(str,r['passed']))} | {r['max_ms']} ms |")
 (folder/'实际得分.md').write_text('\n'.join(lines)+'\n')
 standards=[r for r in rows if r['label'].startswith('std')]
 limit=float(re.search(r'-t\s+([\d.]+)',(d/'数据/config').read_text())[1])
 mx=max(r['max_ms'] for r in standards)
 margin={'platform_limit_seconds':limit,'standard_repeats':len(standards),'max_case_ms':mx,'ratio':limit*1000/mx,'passed':len(standards)>=3 and limit*1000>=4*mx,'evidence':[r['evidence'] for r in standards]}
 (folder/'时限余量.json').write_text(json.dumps(margin,ensure_ascii=False,indent=2))
 print(d.name,[(r['label'],r['score'],r['max_ms']) for r in rows])
