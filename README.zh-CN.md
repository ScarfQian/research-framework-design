# Research Framework Design

[English guide](README.md)

这个 Skill 从论文、博士论文章节或业务材料中提炼框架，说明文章要解决什么问题、各模块分别做什么，以及一项工作究竟把什么交给下一项。交付可以是一段提炼、一份带出处的绘图方案，也可以是能移动节点、修改文字的原生图件。

例如，博士论文中的一句“排放清单为减排优化提供基准”，画在图上还需要说明哪些排放源有可用技术，以及数据如何换算到单井或单站的年度尺度。包内保留了这个原文案例，也给出了两项分析共享同一基准时的画法。另有一份附完整虚构材料的章节方案，可以直接试用。[研究案例与绘图提示词](references/worked-cases.md) · [章节方案 JSON](examples/chapter-plan.json)

## 安装

在 Codex 中个人使用时，可执行以下命令。

```sh
mkdir -p ~/.agents/skills
git clone https://github.com/ScarfQian/research-framework-design.git ~/.agents/skills/research-framework-design
```

在对话中输入 `$research-framework-design`，或直接描述任务。在 Claude Code 中，将仓库克隆到 `~/.claude/skills/research-framework-design`，用 `/research-framework-design` 调用。也可以下载 GitHub ZIP，把解压后的目录命名为 `research-framework-design`，放进相应的 skills 目录，并确认该层能直接看到 `SKILL.md`。[Codex 使用说明](https://developers.openai.com/codex/skills/) · [Claude Code 使用说明](https://code.claude.com/docs/en/skills)

## 使用

把原文、已有图或已确认的方案交给助手，根据当前需要提出要求。

| 目的 | 可以直接这样说 |
| --- | --- |
| 读懂文章 | “梳理这篇论文的研究问题和模块。把真正发生的模型交接写清楚，给出章节或公式出处。” |
| 摘取博士论文原图 | “逐篇摘取参考博士论文的总框架、章节逻辑、架构和技术路线，保留图号、PDF 页和印刷页。沿用已有重点标记，把不相关的放入各篇归档。” |
| 先看方案 | “先设计图，不出图。列出节点、每条线传递的对象、可见标签和阅读顺序。” |
| 绘制原生图 | “按这份方案交可编辑 Draw.io，节点移动后连线应当跟随。”也可指定原生 Visio 或 PPT。 |
| 交给绘图模型 | “把这份框架转成一条绘图提示词，列全图上可见的中文标签。” |

阅读、摘图和设计可以独立完成。Draw.io 是默认编辑格式。Visio 与 PPT 通过当前环境中可用的建图工具生成。交付时应说明预览来自哪份文件，以及在目标软件中实际检查了哪些编辑操作。正式论文图遵循所在项目的制图要求。

## 打开可编辑示例

在仓库根目录执行以下命令。需要 Python 3.9 或更新版本，仅使用标准库。

```sh
python3 scripts/render_drawio.py examples/approval-plan.json approval.drawio
```

用 Draw.io 打开生成的文件，移动右栏的“复核并登记”，可验证连线是否跟随。再修改节点文字，检查它能否独立编辑。示例的 JSON 保留三段虚构流程材料、分支条件和退回路径。[方案 JSON](examples/approval-plan.json) · [可直接打开的源文件](examples/approval.drawio) · [字段和软件交付说明](references/drawing.md)

![三岗业务流程。材料齐全时交复核岗，缺项时退回发起岗补充并重新提交。](examples/approval.png)

仓库的原创说明、代码和虚构示例采用 MIT 许可证。所引论文及外部资源沿用各自的权利和许可条款。[Skill 入口](SKILL.md) · [提炼与摘图规则](references/extraction.md) · [MIT 许可证](LICENSE)
