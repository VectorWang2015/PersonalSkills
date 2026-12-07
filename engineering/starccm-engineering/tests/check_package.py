#!/usr/bin/env python3
"""Dependency-free package checks, not a CFD or model-behavior certification."""
from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
entry = root / 'SKILL.md'
text = entry.read_text(encoding='utf-8')
assert text.startswith('---\n')
front = text.split('---', 2)[1]
assert re.search(r'^name: starccm-engineering$', front, re.M)
assert re.search(r'^description: .+', front, re.M)
assert len(text.splitlines()) <= 150
files = list(root.rglob('*.md'))
assert 1 <= len(list((root/'references').glob('*.md'))) <= 5
for path in files:
    body = path.read_text(encoding='utf-8')
    for link in re.findall(r'\]\(<?([^)>]+)>?\)', body):
        if '://' in link or link.startswith('#'): continue
        target = (path.parent / link.split('#')[0]).resolve()
        assert target.is_relative_to(root), (path, link)
        assert target.is_file(), (path, link)
    for pattern in [r'/(?:home|media|mnt)/', r'\b(?:\d{1,3}\.){3}\d{1,3}\b', r'session-[0-9a-f]{8}', r'(?:api[_-]?key|podkey|auth[_-]?token|password)\s*[:=]']:
        assert not re.search(pattern, body, re.I), (path, 'private-project marker', pattern)
assert (root/'tests/behavior-cases.md').read_text().count('|') >= 50
# Transfer-method text contracts: static coverage only, not simulated agent decisions.
method = (root/'references/05-version-maintenance.md').read_text()
steps = ['确定目标', '还原成功链', '逐项对齐', '选择迁移部分', '最小原生验证', '接受并接续']
positions = [method.index(f'**{step}**') for step in steps]
assert positions == sorted(positions) and len(set(positions)) == 6
for phrase in ['解决的问题→成立前提→实际证据', '物理原理', '设置/调试顺序', '误差预算', '关键物理关系与目标响应']:
    assert phrase in method, phrase
assert '成功先例迁移（V05）' in text
assert '成功链差异（V05）' in (root/'references/02-managed-execution.md').read_text()
scenarios = (root/'tests/behavior-cases.md').read_text().split('## 成功先例迁移：', 1)[1]
assert '设计场景，均未声称实测' in scenarios
assert len([line for line in scenarios.splitlines() if line.startswith('| ')]) == 6
print(f'PASS: frontmatter, {len(files)} Markdown files, local links, private-marker screening; transfer six-step order, entry/debug links and five design scenarios. Not CFD/LLM behavior validation.')
