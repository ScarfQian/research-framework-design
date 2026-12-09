---
name: research-framework-design
description: >-
  Extract and design source-grounded frameworks from research papers, dissertations,
  research plans and business processes. Use for research framework diagrams,
  chapter relationships, method architectures, technical roadmaps, graphical abstracts,
  extracting framework figures from a reading list, or drawing an approved plan.
  中文任务包括提炼研究框架、摘取博士论文框架图、梳理章节逻辑、技术路线图、图形摘要和业务流程图。
  Deliver an evidence-linked outline, drawing plan, editable diagram (Draw.io preferred,
  Visio or PowerPoint on request), or image-model prompt. Use a data-plotting
  workflow for standalone numerical charts.
license: MIT
---

# Research Framework Design

Read the supplied material closely enough to explain what each module does and what each connection means. Choose the deliverable from the request. Respond in the user's language. Follow the requested language for visible labels. By default, use English for scientific figures and the material's language for business diagrams. Retain the source terms when translation affects meaning.

| Request | Deliverable |
| --- | --- |
| Explain the framework or the role of each chapter | A short account of the question, the approach and the supported outcome, followed by the key relationships and their locators. |
| Extract framework figures from references | Original figure or identified panel when available, caption, page numbers, figure-level summary and project tags, organized by source paper. |
| Design a figure or review the plan | An implementable plan with nodes, relationships, visible labels, layout, source locators and unresolved items. |
| Draw it or change software | A native source in the chosen format, a preview from that version when available, and a precise account of what was checked. |
| Write a drawing prompt | A copyable prompt with the composition, connections, exact visible labels and any required source panels. |

### Read for relationships

1. Identify the question, study boundary, unit or scale, and the comparison that would answer it. Mark work as planned, performed, observed or interpreted according to the source.
2. For a study synthesis, read the text first. Compare the candidate framework with the author's figure and caption, then follow important arrows into the receiving chapter's methods, equations or results. For extraction or faithful reconstruction, start from the actual figure and caption. Work from the supplied plan when its contents are already settled.
3. Give each important edge a meaning and a locator. Record what travels, under which condition, at what scale, and where the recipient uses it. Shared inputs can feed parallel analyses. A chapter sequence can express a deepening question. Show feedback only when something returns and changes an earlier step. Treat associations and proposed mechanisms according to the evidence.
4. Choose the figure by purpose. A research framework places the problem above the methods that answer it. A chapter map shows intellectual roles and handoffs. A technical roadmap follows execution and validation. A study overview may include representative outputs. A graphical abstract emphasizes one supported finding or contribution, with its comparison. In a business architecture show responsibilities and interfaces. In a process diagram also show events, decisions, handoffs and endpoints.

Use the [evidence and figure extraction guide](references/extraction.md) for thesis collections, ambiguous relationships, quantitative claims and mixed-panel figures. The [worked cases](references/worked-cases.md) show how a real chapter handoff and a shared baseline change the drawing.

### Design and draw

Give another person enough information to reconstruct the diagram from the plan. Assign IDs to important nodes, identify the labels people will see, attach each edge to its endpoints, and specify the reading order and the use of space. Keep complete citations and calculation detail beside the plan. Put units, conditions or denominators on the canvas when the reader needs them there.

Follow the project's figure and template rules for the requested use. If a project assigns publication figures or scientific-figure reproductions to a particular workflow, hand it the checked plan, original figure identity and requested native format before rendering. A request for extraction or a plan can be completed independently.

Use [drawing and delivery](references/drawing.md) for Draw.io, Visio, PowerPoint and image-model prompts. For a local Draw.io file, the bundled [Python writer](scripts/render_drawio.py) turns a [layout plan](examples/approval-plan.json) into native shapes and attached connectors. Run it from the skill directory or use its absolute path. The writer supports one-page plans with explicit geometry. An existing editor or project renderer can carry out more complex layouts.

### Check the handoff

Read the diagram back as sentences. Each important line should agree with its source, sign, scale and status. Recheck loops, shared inputs and branches after layout changes. For an editable deliverable, reopen the saved file in the target application when available, edit a label, move a connected shape, restore the original layout and generate the preview from the final version. Report separately the saved file, the renderer used for the preview and the editing operations actually checked. When the requested software is unavailable, deliver the verified content and plan and identify the specific remaining operation.
