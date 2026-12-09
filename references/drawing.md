# From a plan to an editable diagram

Start with one sentence describing what the reader should be able to explain after seeing the figure. Record the source version, audience, intended size and language. For a revision, identify the relationships or regions that the user wants to change.

| Part of the plan | What the drawing needs |
| --- | --- |
| Nodes | A stable ID, visible label, role, group and a source locator for substantive claims. |
| Edges | Endpoints, direction, the relationship or item transferred and its source. Give a branch its condition and a feedback path its return point. |
| Layout | Reading order, major regions, alignment, space for connectors, intended dimensions and the relative emphasis of problem, methods and outcomes. |
| Source artwork | Figure and panel, what the reader needs from it, crop boundary and retained keys or units. |
| Delivery | Chosen native format, target size, any requested companion version and how the preview will be obtained. |

Set groups and reading order first. Place shared inputs where both consumers can use them. Draw the primary route, then the branches and returns. Leave space between regions for edge labels. Keep the reasoning, source locators and working IDs in the plan unless a reader needs to see them.

## Draw.io

The [example plan](../examples/approval-plan.json) contains a fictional procedure with three roles, a decision and a return path. Generate a local file from the repository root with Python 3.9 or newer.

```sh
python3 scripts/render_drawio.py examples/approval-plan.json approval.drawio
```

Open the output in diagrams.net or Draw.io Desktop. The authoring tool writes the native XML. It requires no account or Python packages. Export a PNG from the saved diagram to obtain its preview. The [bundled source](../examples/approval.drawio) and [reference preview](../examples/approval.png) illustrate what to inspect.

| JSON field | Meaning |
| --- | --- |
| `title`, `page` | Page name and its positive numeric `width` and `height` in diagram units. |
| `groups` | Optional swimlanes. Each has a unique `id`, a `label`, and page coordinates `x`, `y`, `width`, `height`. Allow room for its header. |
| `nodes` | Editable shapes with `id`, `label` and geometry. With a `group`, coordinates are relative to that group. Without one they are page coordinates. The supported shapes are `box` (default), `decision` and `note`. |
| `edges` | Optional connections with `id`, node IDs `source` and `target`, `label` and `kind`. The kinds `handoff`, `sequence` and `feedback` have arrows. `association`, `comparison` and `membership` are undirected. `hypothesis` is dashed and undirected. State the proposed direction in its label when needed. |
| Edge geometry | Optional `exit` and `entry` take `left`, `right`, `top` or `bottom`. `via` is a list of page-coordinate pairs. `label_offset` is a pair of offsets. `label_position` places the label along the line from −1 at its source to 1 at its target. |
| Plan annotations | Optional `purpose`, `sources` and per-item `evidence` keep the source reasoning with the plan. The writer puts the visible labels on the canvas. |

IDs are unique across groups, nodes and edges. Draw.io reserves `0` and `1` for the model root and default layer. Give each node a positive width and height. Use a fresh output path for a new version, or pass `--force` to replace your generated file deliberately. For a multi-page drawing or a specialized stencil, build it in the editor using the same plan. [Draw.io file format](https://www.drawio.com/docs/reference/file-format/)

## Visio and PowerPoint

When the user specifies Visio, make the primary source a `.vsdx` file. Use native shapes, shape text, groups or containers, and glued connection points for lines that must follow their nodes. In PowerPoint, make the primary source a `.pptx` file. Use native text boxes, editable shapes and connectors. Use the specified slide size and theme. When a connector is positioned by geometry alone, tell the recipient what happens when a connected shape moves.

Create these files with the available application or an appropriate native-format writer. Check the actual selected file and page or slide. If using a substitute renderer for a preview, identify it. A page inserted as a picture can serve as a preview. Editable delivery requires the important nodes, labels and relationships to be individually editable.

## Drawing prompts

Give the model the purpose, aspect ratio, reading direction, placement of regions, actual shapes to draw and the meaning of each important line. Specify the complete visible label set separately from composition instructions. List the exact source panels to attach when a prompt needs them. A prompt and an image it may later produce are different deliverables. The same approved plan can produce a native diagram without using an image model.

## Final readback

Check whether the figure states the research question, substantive dependencies and qualifying conditions accurately. Inspect at the intended use size for clipped text, surprising line crossings, unclear arrowheads and lost group boundaries. Reopen the saved native source where possible, edit a label, move a node with an attached edge, restore the layout and export the final preview. Confirm that the preview came from the delivered version. Follow any project-specific publication or template review before marking a formal figure ready.
