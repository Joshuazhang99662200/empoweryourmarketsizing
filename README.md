<h1 align="center">
  <img src="https://raw.githubusercontent.com/Joshuazhang99662200/empoweryourmarketsizing/main/assets/brand/brand-lockup.png" alt="Empower Your Market Sizing" width="760" />
</h1>

<p align="center">市场规模测算与 BP 复核</p>

<p align="center">
  <a href="https://github.com/Joshuazhang99662200/empoweryourmarketsizing/releases/latest">
    <img src="https://img.shields.io/github/v/release/Joshuazhang99662200/empoweryourmarketsizing?style=flat-square&color=68745f" alt="Latest Release" />
  </a>
  <a href="https://github.com/Joshuazhang99662200/empoweryourmarketsizing/stargazers">
    <img src="https://img.shields.io/github/stars/Joshuazhang99662200/empoweryourmarketsizing?style=flat-square" alt="GitHub Stars" />
  </a>
  <img src="https://img.shields.io/badge/Skill-market--sizing-68745f?style=flat-square" alt="Market Sizing Skill" />
  <img src="https://img.shields.io/badge/Output-Formula--backed%20Excel-68745f?style=flat-square" alt="Formula-backed Excel" />
  <img src="https://img.shields.io/badge/License-MIT-68745f?style=flat-square" alt="MIT License" />
</p>

从研究命题、商业计划书（BP）或已有测算出发，按实际交易关系建立市场规模模型，完成参数研究、逐年计算和核验，最后交付一份可复算的 Excel。

## 能做什么

- **测算新市场**：从客户、用途和购买行为出发，拆出市场需求、交易数量和价格。
- **复核 BP**：还原原有市场规模算法，检查公式、单位、市场边界和关键假设，再按统一口径重算。
- **检查已有模型**：核对变量来源、计算关系、年度变化、情景和结果勾稽。

本 Skill 用于市场规模测算与 BP 市场数字复核，不负责企业估值或完整尽职调查，也不以摘录第三方报告中的市场规模数字代替测算。

## 研究流程

一项研究从输入材料开始，经过口径定义、模型搭建、变量查证和逐年计算，最后形成工作簿。各环节使用同一套变量和计算关系，修改输入后可以沿模型依赖关系重算。

<p align="center">
  <img src="https://raw.githubusercontent.com/Joshuazhang99662200/empoweryourmarketsizing/main/assets/diagrams/research-workflow.svg" alt="市场规模研究流程图：从研究输入到可复算 Excel 的八个阶段" width="1100" />
</p>

<sub>流程按研究输入、市场定义、模型构建、证据整理、参数判断、逐年计算、情景分析与三类核验展开。资料不足时，单独保留推测依据、替代值和证伪条件。</sub>

## 每一步怎么做

### 1. 先把市场范围说清楚

开始计算前，先确定：

- 地域和测算期间；
- 产品或服务、客户类型和使用场景；
- 谁购买、谁付款、谁使用，以及交易发生在哪一层；
- 测算指标和单位；
- 纳入和排除的范围。

行业总市场、可服务需求和企业收入分别计算。设备存量、年度采购量、实物需求和收入也分别处理，不能把不同层级的数字直接相加。

如果某项边界不会改变研究目标，就先列为工作假设继续计算；只有歧义会改变测算对象、又无法合理判断时，才需要补充确认。

### 2. 按交易关系搭模型

Skill 内置 21 种经济关系原子。每次研究只选用实际需要的部分，再按交易过程连接成公式树；现有原子不适用时，可以建立本次研究专用的关系。

| 类别 | 原子 | 用途 |
|---|---|---|
| 基数与采用 | B、E、A、U | 计算主体数量、适用比例、采用比例和使用频次 |
| 量价与合同 | QP、AC、BOM | 计算实物量价、年度合同和单体物料价值 |
| 市场拆分与汇总 | TD、UP、MIX、AGG、RES、FX | 拆分子市场、覆盖反推、结构加权、互斥加总、残差和币种地域换算 |
| 供给与存量 | BAL、MAT、CAP、SF、REP、MAINT、RS | 计算表观需求、材料转换、产能、存量变化、更新和服务支出 |
| 时间变化 | T | 将有依据的变化规则传导到各年度 |

每个计算节点都记录输入变量、公式、单位、输出和适用条件。比例必须有明确分母；客户数、设备数、项目数和采购量不能互相替代；年费也不能再重复乘使用频次。

完整定义和组合示例见 [经济关系原子索引](references/atoms.md)。

### 3. 查数据，记录每个数字从哪里来

优先使用统计原表、企业披露、合同、工艺参数和客户使用数据。使用代理数据时，说明它与目标交易的差异，以及为什么可以用于当前估计。

每个变量保留原始值、原始单位、规范值、换算方式、地域、期间、来源定位和不确定性。以下几种情况分开记录：

| 状态 | 含义 |
|---|---|
| `verified_source` | 已直接读取来源，并核对数字及其定义 |
| `material_claim` | BP 或其他研究材料中的原始主张 |
| `author_estimate` | 原作者给出的估计或预测 |
| `research_inference` | 根据可观察线索和业务机制形成的研究推测 |
| `research_assumption` | 本次研究采用的假设 |
| `derived` | 由其他变量和公式计算得到 |
| `unknown` | 原始资料未披露或目前无法确认 |

原始值未知，不代表研究采用值必须为空；但推测值要和原始观察分开，不能写成已经披露或核实的数据。零值、缺失值和不适用也分别处理。

### 4. 对缺失数据作有依据的估计

资料不完整时，先找可观察的锚点，再判断代理数据与目标交易的差异。对差异作定量调整，说明采用值的理由，并给出替代值、敏感性和证伪条件。

重要预测参数需要回答：历史水平是多少、变化由什么驱动、驱动因素怎样转成数字、未来每年如何变化、什么情况下需要调整。历史数据不足时，明确哪些年份属于重建，不把重建值写成实际披露。

市场采用、量价、产品结构、交付、使用或量产、退出和地域等因素分别建模。没有业务依据的统一增长率只能用于弹性演示，不能直接作为研究基准。

### 5. 计算、重算和核对

复杂预测和 BP 重算以带公式的 Excel 为计算底稿。模型按“原始观察与假设 → 采用参数 → 计算明细 → 结果 → 勾稽检查”组织。

有 BP 原始数字时，同时保留：

- BP 中的原始主张和原公式；
- 按原公式实际复算的结果；
- 按统一口径建立的规范模型；
- 两者之间的差异及其原因。

计算完成后检查三件事：

1. **算术**：公式能否复算，输入变化后下游结果是否更新。
2. **口径**：单位、期间、地域、客户集合和交易层级是否一致，有没有重复计算。
3. **证据**：关键数字是否有独立来源支持；引用转述是否被误当成独立验证。

三类检查分别记录。算术正确不代表市场假设已经得到验证。

## 最终交付

默认只交付一份 `.xlsx` 工作簿。研究过程和结果都放在文件里，不另附一份内容重复的报告。

工作簿根据研究复杂度组织，通常包括：

- **结论与口径**：测算对象、地域、期间、结果和限制；
- **模型与公式**：模型选择理由、公式树、变量定义和单位转换；
- **证据与参数**：原始值、采用值、来源定位、假设和逐年参数依据；
- **计算明细**：年度公式、分支结果和情景输入；
- **敏感性与勾稽**：关键参数影响、差异解释及三类核验结果。

工作簿保留可编辑输入和单元格公式。保存后还要重新打开，检查公式、计算结果、情景切换、缺失值和输入联动。若宿主没有可用的重算工具，会在结果中说明未完成的检查，不把未执行的步骤写成已通过。

## 开始使用

### 下载

从 [GitHub Releases](https://github.com/Joshuazhang99662200/empoweryourmarketsizing/releases/latest) 下载最新版本。当前 Skill 版本为 `6.0.0`。

### 安装

按所用 Agent 宿主的 Skill 安装方式导入发行包，保留 `SKILL.md`、`references/`、`agents/` 和 `vendor/` 的目录关系。入口文件是仓库根目录的 `SKILL.md`。

也可以克隆仓库后，将仓库根目录作为 Skill 源目录：

```bash
git clone https://github.com/Joshuazhang99662200/empoweryourmarketsizing.git
cd empoweryourmarketsizing
```

### 调用

```text
使用 market-sizing 研究这个命题，先定义市场口径，再按实际交易关系搭建模型。
查证关键变量；资料缺失时，区分原始未知和研究采用值，并说明推测依据。
完成逐年计算、情景、敏感性和勾稽，最后交付一份可复算的 Excel。
```

### 宿主需要提供的能力

这是一个指令型 Skill，不自带行业数据库、联网检索服务或独立计算运行时。宿主 Agent 需要能够读取用户文件、检索获准使用的资料、执行计算，并创建和重算 Excel。缺少某项能力时，应在交付中标明相应限制。

## 构建 SkillHub 发行包

仓库提供构建脚本。它按 `publication/package-files.txt` 中的清单复制发行文件，并只在发行副本的 `SKILL.md` 中加入平台元数据，原始研究正文保持不变。

```bash
python scripts/build_skillhub.py
```

发行目录和 ZIP 文件生成在 `dist/`。可使用 SkillHub 官方 CLI 对生成目录运行 `publish <目录> --dry-run`，检查本地元数据。登录、实名认证、提交审核和正式上架需要分别完成；Token 不应提交到仓库。

## 仓库文件

| 路径 | 内容 |
|---|---|
| `SKILL.md` | 研究流程和执行约定 |
| `assets/brand/brand-lockup.png` | README 品牌字标 | 
| `assets/diagrams/research-workflow.svg` | 八阶段研究流程图 |
| `references/methodology.yaml` | 市场口径、证据、推测、参数和交付规则 |
| `references/atoms.md` | 21 种经济关系原子 |
| `references/contracts.md` | 证据、计算、BP 差异桥和输出要求 |
| `references/reasoned-inference.md` | 证据不足时的推测方法 |
| `references/forecast-parameter-evidence.md` | 预测参数的研究与验证 |
| `references/forecast-and-checks.md` | 预测、单位、时间和勾稽检查 |
| `references/bp-reconstruction.md` | BP 原始测算复现与重算 |
| `references/excel-model-and-validation.md` | Excel 模型结构和验收 |
| `references/anthropic-excel-packaging.md` | 最后一步的 XLSX 封装说明 |
| `agents/openai.yaml` | OpenAI Skill 界面和调用提示 |
| `vendor/anthropic-xlsx/` | 随包引入的 Anthropic 官方 XLSX Skill 及必要文件 |
| `publication/` | SkillHub 发布元数据和文件清单 |
| `scripts/build_skillhub.py` | SkillHub 发行包构建脚本 |

## 许可与第三方文件

本项目原创的 Skill、YAML、适配说明和构建代码采用 [MIT License](LICENSE)。`vendor/anthropic-xlsx/` 中的文件来自 Anthropic 官方 `skills/xlsx`，按原样保留，并遵循 [Apache License 2.0](vendor/anthropic-xlsx/LICENSE.txt)。上游版本、提交和文件校验信息见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

本项目独立维护，不代表 Anthropic 官方产品或背书。公开包只包含通用研究方法和执行约定；具体行业案例、研究结果、原始报告和私人材料不随包分发。