# PersonalSkills

个人 AI agent skill 集合，按领域分类整理，供 opencode / DSH / Claude Code 等 agent 框架调用。

---

## 目录结构

```
PersonalSkills/
├── academic/          学术写作与论文分析
├── engineering/       工程仿真与可追溯自动化
├── finance/           金融分析与投资方法论
├── meta/              元技能：生产、管理与选择 skill（含 ask-v）
└── productivity/      需求澄清、沟通与工作流复盘
```

---

## 学术类 (`academic/`)

### academic-defensive-writing-auditor

检测并改写学术论文中防御性、过度免责、面向审稿人的措辞，同时保留必要的科学审慎表达。

- 覆盖 14 种防御性写作模式（D1–D14）
- 区分 NECESSARY_CAVEAT / DEFENSIVE / MIXED / CLEAN
- 输出带严重程度的审计表 + 论文级评分（0–10）+ 优先修改列表
- 支持 audit-only 和 full-paper-cleanup 两种模式

**安装（推荐）：**

```bash
npx academic-defensive-writing-auditor
# 指定目标目录
npx academic-defensive-writing-auditor --dir ./.agents/skills
```

**快速调用：**

```text
Audit this manuscript for defensive writing only.
Preserve necessary scientific caveats.
Rank issues by likely reviewer-perception impact.
```

**14 种模式速览：**
D1 面向审稿人的预先辩驳 · D2 重复否定性免责 · D3 堆砌保留意见 · D4 为不理想结果辩解 ·
D5 为未做的实验辩护 · D6 "公平性"自我辩护 · D7 重复"初步/有限范围"标签 ·
D8 法律式免责措辞 · D9 无关防御性披露 · D10 宣传性补偿形容词 ·
D11 AI 式自动总结句 · D12 证据边界过度标注 · D13 绝对防御性断言 · D14 重新贴标签式贡献声明

---

### drl-marine-writing-skill

DRL（深度强化学习）船舶控制类论文写作指南，覆盖动态定位（DP）、船舶保位、
轨迹跟踪，以及 *Ocean Engineering* / JMSE 相关论文的工程叙事与证据边界。

保留原有 6 篇 OE 及相关期刊的精读基础，并补充 **4 篇 JMSE 论文的定向章节核查**
（Shi & Liu 2020、Wang 2021、Zhu 2021、Gao 2024），不将定向检查等同于全文技术审计。
详见 [JMSE 范文结构、结尾篇幅与写作经验](academic/drl-marine-writing-skill/references/jmse-writing-evidence.md)。

覆盖摘要、引言、符号、方法、结果、讨论、结论与未来工作、术语、方程、表格、图形、
引用、单位、统计复现、常见审稿关注及章节组织/修改流程。新增重点包括：

- 核心学习方程与实际实现一致，不以算法名称替代机制解释；
- 从数字比较提炼工程发现，区分指令活动与能耗、观察与因果归因；
- 结论按“具体动机—方法贡献—定性结果—工程价值”收束；
- 未来方向由发现与未解决问题引出，可合并为 Conclusions and Future Work；
- 分章依据内容功能而非凑章节数，范文观察不等于期刊要求；
- 精确强调表格数值、保留统计口径，并编译检查实际页面。

证据分为 `[Sample]` 样本观察、`[Practice]` 通用惯例、`[Recommend]` 编辑建议。
JMSE 官方章节/篇幅要求尚未在此次核查中确认，投稿前仍需核对当前作者指南。
安装时请复制或链接**整个 skill 目录（含 references/）**；入口包含 name/description
frontmatter，可直接用于项目级 `.dsh/skills/` 安装。

### chinese-technical-writing

面向中文技术方案、设计说明、科研报告与论文的起草和改稿，重点处理遣词造句、主谓安排、句间衔接和段落组织。先保留技术含义与证据强度，再改善中文表达；结合语境处理英翻中、含混用语和防御性旁白，不实行机械禁词替换。

- 区分只检查、仅给草稿、直接修改，遵守不写入或不编译等本轮约定
- 提供泛化改写示例、12 个行为回归场景和无外部依赖的包结构测试
- 宿主无关，可单独安装，不固定调用外部模型、编译器或审稿流程

入口：[SKILL.md](academic/chinese-technical-writing/SKILL.md) · [安装与使用](academic/chinese-technical-writing/README.md)。

---

## 工程类 (`engineering/`)

### starccm-engineering

STAR-CCM+工程自动化：源与几何网格核查、安装版API与实际设置验证、有限预算托管、正常检查点及GPU故障恢复、科学结论边界、真实场图和分级归档。

- 薄入口＋5个按阶段读取的模块，不把案例参数或权限当通用默认。
- 区分编译成功、流场推进、统计充分、数值敏感性与实验验证。
- 不附自动开算脚本、许可证或私有节点配置；由当前任务授权确定可执行范围。
- 支持事件触发的证据提炼与主管审定维护，附包结构检查及行为审阅场景。

入口：[SKILL.md](<engineering/starccm-engineering/SKILL.md>) · [安装与使用](<engineering/starccm-engineering/README.md>)。

---

## 金融类 (`finance/`)

### 财报季：独立主研与复核

- [season-research](finance/season-research/SKILL.md)：分期独立判断，核对税后盈利、现金收付与融资，按[行业](finance/season-research/industry.md)选择反证和估值方法。
- [season-key-review](finance/season-key-review/SKILL.md)：由非作者回原件复算、检查口径和关键反证，给出可落实的裁决。

两项按相邻目录安装；中文读者版交付可另配下列 `human-readable-equity-report`。各自的 `runtime.md` 可用于短上下文任务，不包含个股数据。

包含财报获取/解析工具，以及从金融书籍独立重蒸馏并经匿名留出评测的分析方法，主要面向 A 股财报、基本面与估值任务。

### 标准财报分析工作流

```text
财报获取 → PDF结构化解析 → 行业/方法论分析 → 读者版编辑 → 按需交付
```

1. **cninfo-report-downloader** — 从巨潮资讯下载 A 股年报、季报、半年报 PDF
2. **financial-pdf-parser** — 将 PDF 解析为结构化文本、表格、校验报告和分析上下文
3. 按行业选择分析入口（见下表）
4. 用户需要报告时，用 **human-readable-equity-report** 按理解顺序编辑正文，并按需输出 Markdown / HTML / PDF；普通问答不强制产生文件

> 所有分析 skill 优先接受 `financial-pdf-parser` 的输出目录，而非直接读取 PDF 长文本。
> 如 validation 存在失败项，相关数字必须标为"待核实"，不能静默引用。

### 工具与专项计算 skill

| Skill | 适用场景 |
|---|---|
| **cninfo-report-downloader** | 从巨潮资讯分页查询并下载指定类型的 A 股定期报告；校验 PDF、原子写入，并支持 TXT 转换回退 |
| **financial-pdf-parser** | 把财报 PDF 解析为结构化文本、表格、校验报告和分析上下文；单位与同表勾稽失败会显式告警 |
| **installment-cost-analysis** | 按借款人实际日期现金流计算 IRR/XIRR 和全部分期成本；原书简化式只作窄条件近似 |

### 行业与公司研究 skill

| Skill | 来源 | 内部能力数 | 适用场景 |
|---|---|---|---|
| **bank-comprehensive-analysis** | 《看透银行》价投谷子地 2021 | 8 | 银行商业模式、息差、信用、资本、流动性与条件化估值 |
| **insurance-comprehensive-analysis** | 《读懂保险股》东先生 2021 + 现行官方规则 | 7 | 保险服务/利润/CSM、投资、偿付能力、EV/VNB 与分红约束 |
| **consumer-analysis** | 《吴劲草讲消费行业》吴劲草 2022 | 6 | 消费企业模式、增长、品牌、渠道、供应链、财务与估值资格 |
| **healthcare-valuation** | 《医疗行业估值》郑华 & 涂宏钢 2020 + 现行制度 | 8 | 医疗机构经营预测、资本成本、DCF 与方法交叉验证 |
| **financial-statement-analysis** | 《七步读懂财务报表》 | 7 | 非金融企业三表联动、现金质量、周转、杠杆与异常分诊 |
| **peter-lynch-investment** | 《彼得·林奇的成功投资》 | 5 | 用增长/盈利机制分类、构造可证伪公司主线并复核退出理由 |

### 估值框架 skill

| Skill | 适用场景 |
|---|---|
| **investment-valuation-comprehensive-framework** | 资产、业务、项目、私人/控制权交易与并购的估值方法选择、价值和模型审计 |
| **equity-valuation-comprehensive-analysis** | 具名上市证券的稀释后每股价值、相对定价、反向 DCF 与市场隐含预期 |

### 研究写作与交付 skill

| Skill | 适用场景 |
|---|---|
| **[human-readable-equity-report](finance/human-readable-equity-report/SKILL.md)** | 将已有研究编辑为正式、易理解的中文公司或Top10研报；解释具体因果、统一利润口径，提供模板及离线HTML/PDF导出 |

该入口经过三类公司试读反馈迭代，采用“业务—本期变化—原因—风险”的开篇顺序，将估值集中到专章。包内自带脚本、样式、依赖及小型测试，可整体复制安装。详见[安装与使用](finance/human-readable-equity-report/README.md)。

---

## 元技能 (`meta/`)

### ask-v

手动调用 `/ask-v`，查看当前项目已安装的手动 skill，并根据当前处境获得使用建议；不展示自动调用项、依赖 skill 或自身。需要安装时先确认，再通过随包的标准库 Python 工具 `skillctl` 创建相对链接、递归安装依赖并检查 Git 忽略风险。

入口：[SKILL.md](meta/ask-v/SKILL.md) · 工具：[skillctl](meta/ask-v/scripts/skillctl)。

### book2skill

本仓库唯一启用的图书蒸馏与重蒸馏入口。它从原始书稿建立来源清单、证据账本、公式契约和能力图；刷新旧 skill 时，先在不读取旧实现的条件下独立蒸馏并冻结，再做能力级对照、证据核验和 old/new/no-skill 匿名评测。候选只有在无阻断项且相对旧版不退化时才发布；失败结果会进入下一版回归，而不会被隐藏。

`meta/cangjie-skill` 固定为上游参考实现，目前版本为 v2.5.0。仓库吸收其 Capability Bundle、晋级门、single/compact-pack 和可回滚发布设计，但不同时安装两个同义入口，避免触发竞争与双线漂移。

---

## 工程与效率工作流（上游适配）

以下 9 个 skill 来自 [mattpocock/skills](https://github.com/mattpocock/skills)（commit `abeeaf9`，MIT）；各目录的 `UPSTREAM.md` 记录原路径、许可和本地改动。自动调用项也可手动调用，或由其他 skill 加载。

- [code-review](engineering/code-review/SKILL.md) — **手动**；单个审查子 agent 分别报告规范与需求符合性，按项目约定检查交付历史。
- [grill-with-docs](engineering/grill-with-docs/SKILL.md) — **手动**；结合设计访谈、术语表与 ADR 记录。
- [domain-modeling](engineering/domain-modeling/SKILL.md) — **自动**；澄清领域术语，按项目约定维护术语表与决策记录。
- [grill-me](productivity/grill-me/SKILL.md) — **手动**；加载 grilling，逐轮澄清计划与设计。
- [grilling](productivity/grilling/SKILL.md) — **自动**；按决策依赖树开展访谈，等待用户确认共同理解。
- [to-questionnaire](productivity/to-questionnaire/SKILL.md) — **手动**；把待外部补充的信息整理成异步问卷。
- [wait-what](productivity/wait-what/SKILL.md) — **手动**；用用户当前语言、短句和项目术语重新解释。
- [retro](productivity/retro/SKILL.md) — **手动**；复盘会话中的环境、工具与 steering 文件改进点。
- [writing-for-agents](productivity/writing-for-agents/SKILL.md) — **自动**；组织供 agent 使用的文档、上下文指针与 skill 入口。

---

## 安装

推荐使用 `meta/ask-v/scripts/skillctl`，只依赖 Python 3 标准库和 Git，不需要 PyYAML。在本仓库根目录执行，将 `../your-project` 替换为目标项目：

```bash
SKILLCTL="$PWD/meta/ask-v/scripts/skillctl"
"$SKILLCTL" --project ../your-project list --manual
"$SKILLCTL" --project ../your-project install ask-v code-review grill-with-docs
"$SKILLCTL" --project ../your-project list --manual --installed
"$SKILLCTL" --project ../your-project doctor
```

- 默认 catalog 根据脚本真实位置向上查找仓库根目录，也可用 `--catalog DIR` 指定；排除 Git 子模块。
- 默认目标为 `<project>/.opencode/skills`；其他宿主可用 `--target .agents/skills` 或 `--target .dsh/skills`。相对 target 路径以 project 为基准。
- `install` 递归安装声明的依赖，使用相对符号链接；正确链接跳过，同名冲突报错且不覆盖。可先加 `--dry-run` 查看计划。
- `list --json` 提供结构化清单；`remove <name>` 仅移除 catalog 链接，并保护仍被依赖的 skill。
- `doctor` 检查失效链接、依赖、重名、头部和 Git 忽略风险；错误或警告均返回非零，并报告已安装自动 skill 的 description 总字符数。

**项目里的 skill 链接是本机绑定的，不应进入该项目的 Git 仓库，建议加入项目的 `.gitignore`：**

```gitignore
.opencode/skills/
```

使用其他 target 时相应调整规则。工具只给出警告和建议，不自动修改 `.gitignore`；已经被 Git 跟踪的链接，仅新增忽略规则不会将其移出索引。安装后使用新会话发现 skill；其他宿主如要求重启，按其发现机制处理。

手动链接仍可作为备选。在本仓库根目录执行，先创建目标目录，再建立相对 symlink；依赖需自行补齐，忽略规则也需自行检查：

```bash
mkdir -p ../your-project/.opencode/skills
ln -s "$(realpath --relative-to=../your-project/.opencode/skills meta/ask-v)" ../your-project/.opencode/skills/ask-v
```

如需审查图书蒸馏上游实现，先初始化参考子模块：

```bash
git submodule update --init --recursive
```

`academic-defensive-writing-auditor` 也可直接通过 npx 安装：

```bash
npx academic-defensive-writing-auditor --dir ./.agents/skills
```

下载器的 TXT 转换可使用 `pdfplumber`，未安装时会尝试系统 `pdftotext`。使用完整 `financial-pdf-parser` 前需安装 Python 依赖：

```bash
python -m pip install pymupdf pymupdf4llm pdfplumber camelot-py opencv-python
```
