# Empower Your Market Sizing

从研究命题、商业计划书（BP）或已有测算建立可解释、可复算的市场规模模型，**默认只交付一份完整公式Excel**。

**Skill：`market-sizing` · 版本：6.0.0 · 原创内容许可：MIT**

## 研究到交付

1. 定义地域、年份、产品、客户、交易层级与包含/排除项，按实际经济关系组合模型。
2. 查证输入；信息不足时从锚点、代理差异、机制和约束作合理推测，分开原始未知与采用值。
3. 论证重要参数的历史、数值取舍、逐年路径、替代值和失效条件。采用、量价、结构、交付、使用/量产、退出与地域分别传导，增速和份额优先作为结果。
4. 执行公式代入、情景、敏感性与勾稽，区分算术、口径和独立证据。
5. 最后调用随包引入的Anthropic官方XLSX技能，组织、格式化、重算并验收工作簿。

逻辑、公式树、参数与来源、年度计算、结果、情景和勾稽均写进该Excel。中间脚本、快照、JSON和预览留在工作目录，用户另有要求时再增加交付物。

## 使用

从[最新发布版本](https://github.com/Joshuazhang99662200/empoweryourmarketsizing/releases/latest)下载通用Skill包，按宿主约定安装其中的`market-sizing/`目录，调用：

```text
使用 $market-sizing 研究这个命题或复核这份BP。
建立实际交易对应的公式，论证历史、驱动与逐年参数；数据不足时作有依据的合理推测。
最后用内置Anthropic XLSX技能组织和封装，只交付一份含逻辑、依据、公式、结果、情景及勾稽的Excel。
```

本包为指令型Skill，需要宿主提供读取、研究和计算工具。YAML定义执行约定，不是独立预测程序；21种经济关系按问题组合，不套固定行业模板。

## 入口与文件

| 文件 | 作用 |
|---|---|
| [SKILL.md](SKILL.md) | 研究流程、单Excel交付与最终封装入口 |
| [references/methodology.yaml](references/methodology.yaml) | 证据、合理推测、参数、动态结构、Excel与交付约定 |
| [agents/openai.yaml](agents/openai.yaml) | 界面和调用提示 |
| [references/atoms.md](references/atoms.md) | 21种经济关系索引 |
| [references/anthropic-excel-packaging.md](references/anthropic-excel-packaging.md) | Anthropic XLSX与本Skill、宿主工具的衔接 |
| [vendor/anthropic-xlsx/SKILL.md](vendor/anthropic-xlsx/SKILL.md) | 固定版本的Anthropic官方XLSX技能原文 |
| [publication/skillhub-frontmatter.yaml](publication/skillhub-frontmatter.yaml) | SkillHub上架元数据 |

公开包只保留通用方法、执行约定和必要依赖。具体行业案例、反例、研究结果、原始报告和私人输入不随包分发；从研究中形成的通用方法与错误检查继续保留。

## Excel封装约束

最终文件保留可重算公式和可追溯依据，不能用静态结果伪装公式模型。缺失与真实0分开，检查选中情景的原始采用单元格；数量池互斥，合同确认与使用收费分开。

上游建议服从用户与宿主规则，不强制改写模型或安装软件。默认`.xlsx`；用户要求`.xls`时使用真实BIFF8并核查旧版兼容。重算、保存重开和联动检查分别记录，退出码0不自动代表业务检查通过。

## 构建SkillHub发行包

```bash
python scripts/build_skillhub.py
```

按[发布文件清单](publication/package-files.txt)复制文件，只给发布副本补入平台要求的`slug`、`version`和`displayName`，研究正文保持一致。生成目录及ZIP位于`dist/`，可用官方CLI执行`publish <目录> --dry-run`作本地元数据预检。

SkillHub账号登录、平台要求的实名认证和审核分别完成；GitHub发布、提交审核与上架分别核实。Token不进入仓库。

## 许可与来源

原创Skill、YAML、适配说明和构建代码采用[MIT License](LICENSE)。随包Anthropic XLSX文件保留[Apache 2.0许可](vendor/anthropic-xlsx/LICENSE.txt)、固定提交和逐文件校验值，见[第三方声明](THIRD_PARTY_NOTICES.md)。上游文件未经修改，也未重新授权任何第三方报告或数据。
