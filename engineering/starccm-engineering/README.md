# starccm-engineering

面向Simcenter STAR-CCM+的工程skill：先选择合适的模型、网格、初边界与解析能力，再用有限预算连续求解和目标响应形成可追溯成果。

入口为[SKILL.md](<SKILL.md>)；船舶自由面仍从[06工程基线](<references/06-ship-vof-engineering-baselines.md>)开始，静斜航与强迫艏摇分别按需读[07](<references/07-static-drift.md>)/[08](<references/08-forced-yaw.md>)，其余五模块处理原生实现、运行和交付。06提供有效网格/初边界、完整配置diff、分层启动与八项实际证据自查；参考数值带适用条件，工程假设和新任务验证与之配套。

## 使用与维护

将整个目录放入宿主支持的技能目录并按触发加载。实际建模/运行依据用户目标、目标安装、合法许可和当前资源授权；本包是方法指导，不含启动求解脚本或私有工程资产。原始出处与项目证据留私有，公共经验经审定后发布，版本见[CHANGELOG.md](<CHANGELOG.md>)。

## 静态检查

```bash
python3 -B tests/check_package.py --self-test
```

检查八模块/引用/隐私、工程文字契约和[28个正面设计场景](<tests/behavior-cases.md>)；七项内存变异检验静态遗漏可被拒绝，并运行[公式符号/量纲及合成检查](<tests/check_formulas.py>)核Prime I、移矩/功率、ALE、谐波与周期功。后者仅为代数/数值恒等式检查；全部结果均不是新CFD、原生API或LLM行为实测。
