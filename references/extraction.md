# Extracting the framework

Start with the reader's question. A useful chapter map can be recovered from a dissertation with no overview figure. A paper with a polished overview can still require the equations to establish what actually crosses a module boundary.

## Find the evidence

| Where to look | What to recover | A question worth checking |
| --- | --- | --- |
| Introduction and research objectives | Investigated object, practical question, boundary and intended comparison | Which part of the question explains the choice of scale or method? |
| Data, methods, equations and scenarios | Definitions, inputs, transformations and shared assumptions | Which output is used downstream, in what units, after what selection or aggregation? |
| Figures, captions and the paragraphs that cite them | Grouping, direction, exceptions and the role of individual panels | Does the panel define an input, illustrate a step, show an intermediate quantity or report an outcome? |
| Results, chapter summaries and discussion | Observed or modelled findings, interpretation and scope | Which statement follows from the comparison, and which explanation remains a hypothesis? |

Record a concise claim and its locator, such as the document version, section, equation, figure or table. For a PDF, distinguish the physical PDF page from the printed page. Preserve the original term alongside a translated label when a change of language can hide a denominator, direction, time unit or spatial scale.

For example, two chapters can share an inventory while only one sends an estimate to a third chapter. Draw one input with two outgoing lines. Add a separate, labelled handoff to the receiving chapter if its methods actually use that estimate. If the next chapter only takes up a related question, use ordering or a short note. For conflicting text and artwork, record both locators, retain their common content and identify the relationship that needs clarification.

## Decide what a line claims

| Relationship | Evidence needed | How to show it |
| --- | --- | --- |
| Handoff | The recipient actually consumes a quantity, record, decision or parameter | Point to the recipient. Label the object and any conversion needed to use it. |
| Shared input or comparison | Both analyses use a common baseline, dataset or condition | Put the common element once and connect it to both uses. Put compared cases at the same level. |
| Association | The study reports co-variation in a defined sample | Identify the sample and measure. A labelled line without an arrow is often sufficient. |
| Proposed mechanism | A theory or author interpretation specifies a pathway | Mark its status as proposed or untested. Use a causal label for a supported claim at the strength of the study design. |
| Feedback | A later result or event changes an earlier state or reopens a decision | Name the returned item and the step it re-enters. |
| Business structure | Materials define responsibilities, ownership or an interface | Group by responsibility. Add a decision or exception path when a rule identifies its condition and next action. |

For a graphical abstract, locate the primary finding and its baseline. Check the direction, unit, denominator and the population or scenario to which it applies. Show materially different subgroup outcomes when a single overall arrow would misrepresent the finding. A study proposal can end at the planned comparison. A method paper can end at its validation if the paper actually reports one.

## Extract figures across a reading list

Use the bibliography and priority records supplied for the task. Cover the full requested set. Read the figure list, search the body for captions and inspect the actual pages. A chapter framework, mechanism diagram, conceptual architecture or research logic diagram can qualify under a generic caption. A map or a result chart can contain an explanatory panel. Decide by the role of the individual figure or panel.

Store each extracted figure once under its source paper. A citing manuscript, theme or priority list can link to that copy. Reuse the user's directory conventions. For a new collection, a compact layout is sufficient.

```text
collection/
  index.tsv
  papers/
    paper-id/
      notes.md
      figures/
      archive/
```

Record the paper ID and version, original caption and figure number, PDF and printed page where available, the framework contribution, the type of asset and its location. Identify a crop as a crop. Preserve cross-panel arrows, legends, units and labels needed to understand it. A transcription or an independently reconstructed diagram gets its own description. For an unreadable page or missing full text, record the gap at that paper.

Keep the author's or user's exact priority tag and the object it applies to. A citation count needs its manuscript version, counting unit and chapter range. Count mentions of a particular figure separately from citations to its paper. A popularity tag needs an identifiable ranking or source. A frequently cited dissertation can contain many figures of little relevance to the collection.

A classification review can be delivered as recommendations. When the user asks to reorganize files, move the extracted items to the archive within their own paper's folder, record the reason, and recheck links from the paper notes and collection index. Preserve the original PDF. For a public collection, link to the original or use a figure for which redistribution is permitted.

## Translate evidence into a layout

Give each inset a specific job, such as showing the study boundary, the structure of a matrix or which variable changes between scenarios. Keep its original figure and panel address in the plan. When the artwork is unavailable, use a clearly schematic representation supported by the text. When adapting another study's layout, verify the scientific content of every node and edge against the study being drawn.

For a methods-focused framework, put the question where it explains the design, use shapes to show what the modules actually represent and stop where the method or comparison is fully specified. Reserve numerical findings for a figure whose reader needs them. In a chapter map, give visual weight to substantive handoffs. In a business process, make the branch labels and receiving roles visible at the points of transfer.

## Method sources

These projects informed the reading, planning and delivery practices. Their links are available for readers who want to explore the original approaches.

- Close reading and checking claims against figures and evidence. [Paper Insight](https://github.com/Stars-Shen/Paper-insight-skill) · [Paper Reading Skill](https://github.com/xy-lo/paper-reading-skill) · [Nature Skills](https://github.com/Yuan1z0825/nature-skills)
- Reverse outlines, correspondence between questions and methods, and checking a proposed research design from another perspective. [Research Paper Writing Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) · [Supervisor Skills](https://github.com/HKUSTDial/Supervisor-Skills) · [Social Science Paper Writing Skill](https://github.com/fakerqwq/social-science-paper-writing-skill) · [Academic Research Skills](https://github.com/Imbad0202/academic-research-skills)
- Delivering editable Office documents and rebuilding figures with native Visio objects. [Codex Claude Academic Skills](https://github.com/zLanqing/codex-claude-academic-skills) · [Codex Visio Paper Figure Skill](https://github.com/pengjunchi0/codex-visio-paper-figure-skill)
