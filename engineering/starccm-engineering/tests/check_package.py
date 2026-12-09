#!/usr/bin/env python3
"""Dependency-free STATIC document contracts; no CFD, native/API or LLM behavior validation."""
from pathlib import Path
import re,sys
ROOT = Path(__file__).resolve().parents[1]
MODULES = ['01-native-preflight.md','02-managed-execution.md','03-scientific-evidence.md','04-media-retention.md','05-version-maintenance.md','06-ship-vof-engineering-baselines.md']
BASELINE = 'references/' + MODULES[-1]
EXPECTED = {'SKILL.md','README.md','CHANGELOG.md','tests/behavior-cases.md','tests/check_package.py'} | {'references/'+name for name in MODULES}
CONTRACTS = {
 'half_domain': ['零漂角','优先评估并采用中心面半域','反射关系','LES/混合'],
 'free_surface': ['全域各向异性细带','实际流体边界','最短有效波长','Fr=','Re='],
 'effective_wake': ['更粗或相等','确实更细','水面内','自由面带外','同高截线'],
 'wall_core': ['y+','h1=','hn=','相邻核心的法向尺度','实际Δx/Δy/Δz'],
 'initial_boundary': ['全流体域两相匀速初场','无穿透/无滑移','出口和顶部压力','零速受迫任务另审'],
 'scoped_configuration': ['21.02.007-R8','FIXED 16','URF','AMG tolerance','强度1%','profile存在','先例原生值','新对象原生值'],
 'resolution': ['Co≈','u_grid','相子步控制VOF输运','最高所需频率'],
 'three_levels': ['硬崩溃保护','启动诊断','晚窗响应质量','NaN/Inf','影响体积','持续扩大','有界协作停查'],
 'thresholds_debug': ['速度比不是阻尼误差界','场图＋完整配置diff＋初边界/网格','量纲','细的面通量'],
 'scope_evidence': ['ITTC','2024 Rev.02','未闭合','不是新船万能数值']
}

def check_texts(texts):
    assert set(texts)==EXPECTED, ('package file whitelist', set(texts)^EXPECTED)
    entry=texts['SKILL.md'];assert entry.startswith('---\n')
    front=entry.split('---',2)[1]
    assert re.search(r'^name: starccm-engineering$',front,re.M)
    assert re.search(r'^description: .+',front,re.M)
    assert len(entry.splitlines())<=65 and '06 船舶工程基线' in entry
    assert entry.index('06 船舶工程基线')<entry.index('01 源与原生实现')
    for name,text in texts.items():
        if not name.endswith('.md'):continue
        for link in re.findall(r'\]\(<?([^)>]+)>?\)',text):
            if '://' in link or link.startswith('#'):continue
            target=(ROOT/name).parent.joinpath(link.split('#')[0]).resolve()
            assert target.is_relative_to(ROOT), (name,link)
            assert str(target.relative_to(ROOT)) in texts, (name,link)
        for pattern in [r'/(?:home|media|mnt)/',r'\b(?:\d{1,3}\.){3}\d{1,3}\b',r'session-[0-9a-f]{8}',r'(?:api[_-]?key|auth[_-]?token|password)\s*[:=]']:
            assert not re.search(pattern,text,re.I), (name,'private marker')
    body=texts[BASELINE]
    assert all(f'## B{i:02d}' in body for i in range(1,10))
    for group,phrases in CONTRACTS.items():
        assert all(p in body for p in phrases), ('static coverage',group)
    assert all(term in texts['references/02-managed-execution.md'] for term in ['硬保护','启动诊断','完整窗','实际字段','有限'])
    method=texts['references/05-version-maintenance.md']
    assert '关键物理关系与目标响应' in method
    steps=['确定目标','还原成功链','逐项对齐','选择迁移部分','最小原生验证','接受并接续']
    assert all(f'**{step}**' in method for step in steps)
    assert [method.index(f'**{step}**') for step in steps]==sorted(method.index(f'**{step}**') for step in steps)
    for file,terms in {
        'references/02-managed-execution.md':['失败','重算','游标','整体替换','已注册硬保护'],
        'references/03-scientific-evidence.md':['原始','非均匀采样','源项','限定结论'],
        'references/04-media-retention.md':['活源','resolved绝对路径','挂载','原始数值完整保留']
    }.items():
        assert all(term in texts[file] for term in terms), ('retained compact baseline',file)
    cases=texts['tests/behavior-cases.md'];ids=re.findall(r'^\| (E\d+) \|',cases,re.M)
    assert ids==[f'E{i:02d}' for i in range(1,21)]
    assert '未声称' in cases and '静态契约' in cases
    return len(CONTRACTS)

def self_test(texts):
    mutations=[('missing_core',lambda d:d.pop(BASELINE)),
               ('lost_effective_wake',lambda d:d.__setitem__(BASELINE,d[BASELINE].replace('更粗或相等','尺寸待核'))),
               ('lost_hard_protection',lambda d:d.__setitem__(BASELINE,d[BASELINE].replace('NaN/Inf','失效待核'))),
               ('lost_initial_field',lambda d:d.__setitem__(BASELINE,d[BASELINE].replace('全流体域两相匀速初场','初态待核'))),
               ('lost_scope',lambda d:d.__setitem__(BASELINE,d[BASELINE].replace('不是新船万能数值','参数起点')))]
    for name,change in mutations:
        mutated=dict(texts);change(mutated)
        try:check_texts(mutated)
        except (AssertionError,KeyError):continue
        raise AssertionError(('expected static mutation rejection',name))
    return len(mutations)

if __name__=='__main__':
    texts={str(p.relative_to(ROOT)):p.read_text(encoding='utf-8') for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    groups=check_texts(texts);mutations=self_test(texts) if '--self-test' in sys.argv else 0
    print(f'PASS STATIC ONLY: six modules, links/privacy, {groups} coverage groups, 20 design scenarios, {mutations} mutation rejections. Not CFD/API/native/LLM behavior validation.')
