# -*- coding: utf-8 -*-
"""Build the final report from saved platform evidence and final local files."""
from pathlib import Path
import json,re,hashlib
ROOT=Path(__file__).resolve().parents[1]
LABELS={
'lantern':{'grid':('逐格覆盖','O(k max(n,m)+nm)'), 'timestamp':('行列末次操作逐格统计','O(k+nm)'), 'quadratic':('操作间相互影响','O(k²)'), 'hybrid':('时间戳与操作对枚举结合','O(k+min(nm,k²))')},
'platter':{'enumeration':('枚举各值出现次数','O((k+1)^n n)'), 'count-dp':('物品数、总价值 DP','O(n⁴k³)'), 'window-dp':('二维 DP 滑动窗口','O(n⁴k²)'), 'difference-naive':('差值背包枚举重数','O(n³k²)'), 'split':('递归拆分计数背包','O(n³k log(k+1))')},
'relief':{'special':('仅特殊性质 A','O(n+m)'), 'subset':('正向状压 DP','O(n³+n²2^n)'), 'heap-special':('枚举起点堆扩张＋特殊性质','O(n(n+m)log(n+1))'), 'divide-special':('最大门槛分治＋特殊性质','O(n(n+m))'), 'kruskal':('独立 Kruskal 合并','O(m log(m+1)+(n+m)α(n))'), 'wrong-a':('错误地按 a 排序','错误算法')},
'blocks':{'plain':('完整前缀扫描','O(qn²L)'), 'scan':('提前停止的左侧扫描','O(qnL²)'), 'lookup':('每个询问独立二分查表','O(nL log(n+1)+qL²log(n+1))')}}
TITLES=['灯光表演','点心拼盘','物资援助','搭积木']
allrows=[]
for i,d in enumerate(sorted(ROOT.glob('T*')),1):
 name=d.name.split('_')[1];folder=d/'审题/线上'
 records=json.loads((folder/'结果汇总.json').read_text())['records'];by={x['label']:x for x in records}
 for label in LABELS[name]:assert label in by,(name,label)
 margin=json.loads((folder/'时限余量.json').read_text());assert margin['passed']
 sample=json.loads((folder/'公开样例结果.json').read_text());assert all(x['status']=='Accepted' for x in sample['samples'])
 fingerprint=(folder/'probe-formal-fingerprint.txt').read_text();assert 'score: 100, status: Accepted' in fingerprint
 assert len(re.findall(r'> test \d+:.*status: Accepted',fingerprint))==20
 manifest=json.loads((d/'审题/上传包清单.json').read_text())
 for f,h in manifest['files'].items():assert hashlib.sha256((d/'数据'/f).read_bytes()).hexdigest()==h,(d,f)
 lines=['# 平台算法得分与复杂度','', '正式配置为20个独立计分点，每点5分。下表来自当前输入版本的逐点记录；优化做法越档如实接受。','', '| 做法 | 理论时间复杂度 | 平台实测分数 | 通过点 |', '| --- | --- | ---: | --- |']
 for label,(title,complexity) in LABELS[name].items():
  row=by[label];lines.append(f"| {title} | {complexity} | {row['score']} | {','.join(map(str,row['passed']))} |")
 lines+=['','满分程序至少三轮正式数据均为100分。具体源码、哈希、提交编号及完整逐点用时和内存见 [结果汇总](结果汇总.json)。公开样例见 [单独校验记录](公开样例结果.json)，不计入上述分数。','',f"最终时限 {margin['platform_limit_seconds']:g} 秒，标程最大单点 {margin['max_case_ms']} ms，余量 {margin['ratio']:.2f} 倍。"]
 if name=='blocks':lines+=['','L≤31。保留用户指定的300、2000、3×10⁴、3×10⁵四档；查表实现实测满分，不为限制其分数继续扩大规模或缩短标程余量。']
 if name=='relief':lines+=['','复杂度按单组计算，多测求和。特殊性质10分位于15、16点，与一般规模档并列。堆扩张结合特殊性质实测80分，不再沿用原预估50分作为上限。']
 (folder/'算法得分与复杂度.md').write_text('\n'.join(lines)+'\n')
 allrows.append((i,d.name,TITLES[i-1],margin,len(sample['samples'])))
text=['# NOIP3 平台验题记录','', '2026-12-01，心友队题组80，题号4546–4549。80个正式计分点和15组公开样例均完成平台验证；四题各至少三轮标程正式点100分。','', '| 题目 | 时限 | 标程最大单点 | 余量 | 公开样例 |', '| --- | ---: | ---: | ---: | ---: |']
for i,d,title,m,ns in allrows:text.append(f"| T{i} {title} | {m['platform_limit_seconds']:g} 秒 | {m['max_case_ms']} ms | {m['ratio']:.2f} 倍 | {ns}组通过 |")
text+=['', '各做法的分数、复杂度和通过点：','']
for i,d,title,_,_ in allrows:text.append(f'- [T{i} {title}](../{d}/审题/线上/算法得分与复杂度.md)')
text+=['', '数据修订包括：规模贴近分档上限、数值跨度检查；T3高门槛与退化结构、64位总和；T4非首项最大、反向变化数对、避免连续全局最大值导致统一捷径。每份输入和答案均不超过128 MiB，包内仅含配置、输入与答案。', '', '公开样例采用临时完整包，把末尾编号输入、答案替换为公开样例内容后实测。配置文件名映射与0分点试验没有作为成功证据。完成后完整重传正式包，使用只接受正式输入指纹的探针确认恢复；探针与普通标程的性能记录分开统计。', '', '平台配置更新存在延迟；仅编辑config或仅传config的ZIP不作为生效证据。T2在最终完整包更新后重新复核各部分分得分。平台比较器已实际拒绝额外输出、缺失输出和错误值。', '', '本地正确性、规模极差、文件大小、独立答案与负例检查均已执行。峰值内存使用平台逐点记录；本地计时不代替平台。组织方自动查重、独立盲审和视频仍待完成，本记录不等于正式出版交付。']
(ROOT/'审题/平台验题进度.md').write_text('\n'.join(text)+'\n')
