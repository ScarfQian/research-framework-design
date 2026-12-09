# Research Framework Design

[中文使用说明](README.zh-CN.md)

An agent skill for turning a paper, dissertation or business procedure into an evidence-linked framework and an editable diagram. It follows a connection into the receiving chapter, equation or decision before putting an arrow on the page.

For example, a dissertation may say that its emissions inventory feeds a technology model. The figure becomes more informative once the authoring agent identifies which sources qualify, the conversion to annual per-well or per-station values, and where the next model uses those quantities. The [worked cases](references/worked-cases.md) trace two published examples. The [fictional chapter plan](examples/chapter-plan.json) includes its own source so you can try the workflow without obtaining a paper.

## Use it

Attach the material or point the agent to files it can read. Ask for the output you need.

| If you need | Try asking |
| --- | --- |
| To understand an article | “Identify the research question, the important modules and what each module passes to the next. Cite the relevant sections or equations.” |
| A thesis figure collection | “Extract research frameworks, chapter maps, method architectures and technical roadmaps from this reading list. Keep figures under their source thesis and preserve my priority tags.” |
| A drawing plan | “Design the framework first. Give me the nodes, the meaning of each line, a short label set and the reading order.” |
| An editable figure | “Use the approved plan to create a Draw.io file. I need to move the nodes and change their labels.” You can request native Visio or PowerPoint instead. |
| A drawing prompt | “Write one image-model prompt from this plan, with the complete set of visible labels.” |

The guides and text workflow work on their own. The bundled writer generates one-page Draw.io files with Python 3.9+ and the standard library. The Visio and PowerPoint guides describe how to build and verify native files with a capable writer or application in the host environment. Publication figures follow the project's figure workflow.

## Install

For a personal Codex installation, clone this repository into the user skills directory.

```sh
mkdir -p ~/.agents/skills
git clone https://github.com/ScarfQian/research-framework-design.git ~/.agents/skills/research-framework-design
```

Invoke `$research-framework-design` in Codex, or describe the task in your own words. For Claude Code, use `~/.claude/skills/research-framework-design` as the clone destination and invoke `/research-framework-design`. You can also extract the GitHub ZIP into a directory named `research-framework-design` under the relevant skills directory. Its immediate child should be `SKILL.md`. [Codex skills](https://developers.openai.com/codex/skills/) · [Claude Code skills](https://code.claude.com/docs/en/skills)

## Try the editable example

From the repository root, generate a diagram from the included fictional approval procedure.

```sh
python3 scripts/render_drawio.py examples/approval-plan.json approval.drawio
```

Open `approval.drawio` in Draw.io. Move the review step in the right-hand lane, then edit its text. The incoming connector stays attached to that shape. The JSON stores the source statements, role ownership and the return path for an incomplete application. [Input plan](examples/approval-plan.json) · [Ready-to-open diagram](examples/approval.drawio) · [Plan fields and software handoff](references/drawing.md)

![Three-role approval process. Complete applications go to review. Incomplete applications return to the applicant for correction and resubmission.](examples/approval.png)

The [skill instructions](SKILL.md) describe the workflow. The [extraction guide](references/extraction.md) covers figure provenance, chapter relationships and collecting figures by source paper. The repository's original instructions, code and fictional example are available under the [MIT License](LICENSE). The cited publications and linked resources retain their own rights and terms.
