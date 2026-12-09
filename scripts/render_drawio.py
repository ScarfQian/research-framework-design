"""Write a single editable draw.io page from a UTF-8 JSON plan."""

import argparse
import errno
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import xml.etree.ElementTree as ET


# Each lane and its nodes share a palette, in plan order.
LANE_PALETTES = (
    ("fillColor=#DCEDE7;swimlaneFillColor=#F4F9F7;strokeColor=#87A89B;fontColor=#234C41;",
     "strokeColor=#507D70;fontColor=#183F34;"),
    ("fillColor=#DEE9F4;swimlaneFillColor=#F4F7FB;strokeColor=#91A7BB;fontColor=#2D4E68;",
     "strokeColor=#507491;fontColor=#263F54;"),
    ("fillColor=#F3E8D6;swimlaneFillColor=#FCF9F4;strokeColor=#B7A17B;fontColor=#65502D;",
     "strokeColor=#927B56;fontColor=#4A3921;"),
)
LANE_STYLE = (
    "swimlane;horizontal=1;startSize=42;rounded=1;arcSize=3;collapsible=0;"
    "html=0;whiteSpace=wrap;fontSize=18;fontStyle=1;"
)
NODE_STYLE = "html=0;whiteSpace=wrap;fillColor=#FFFFFF;strokeWidth=1.5;"
UNGROUPED_COLORS = "strokeColor=#405864;fontColor=#334B58;"
SHAPES = {
    "box": "rounded=1;arcSize=12;fontSize=17;",
    "decision": "rhombus;fontSize=16;",
    "note": "shape=note;size=14;fontSize=17;",
}
EDGE_STYLE = (
    "edgeStyle=orthogonalEdgeStyle;rounded=1;html=0;startArrow=none;"
    "strokeColor=#405864;strokeWidth=1.8;fontColor=#334B58;fontSize=14;"
    "labelBackgroundColor=#FFFFFF;"
)
ARROW = "endArrow=block;endFill=1;"
EDGE_ENDINGS = {
    "handoff": ARROW,
    "sequence": ARROW,
    "feedback": ARROW,
    "association": "endArrow=none;",
    "comparison": "endArrow=none;",
    "hypothesis": "endArrow=none;dashed=1;",
    "membership": "endArrow=none;",
}
SIDES = {"top": ("0.5", "0"), "right": ("1", "0.5"),
         "bottom": ("0.5", "1"), "left": ("0", "0.5")}
INVALID_XML_CHAR = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]")


def xml_text(value, field):
    if not isinstance(value, str):
        raise ValueError(f"{field} must be a string")
    if INVALID_XML_CHAR.search(value):
        raise ValueError(f"{field} contains a character forbidden in XML 1.0")
    return value


def number(value, field, *, positive=False):
    # mxGraph stores geometry as double-precision numbers.
    if type(value) not in (int, float) or not -sys.float_info.max <= value <= sys.float_info.max:
        raise ValueError(f"{field} must be a finite number")
    if positive and value <= 0:
        raise ValueError(f"{field} must be positive")
    return value


def dimensions(item, path):
    return {key: str(number(item.get(key), f"{path}.{key}", positive=True))
            for key in ("width", "height")}


def records(plan, key, used_ids):
    items = plan.get(key, [])
    if not isinstance(items, list):
        raise ValueError(f"{key} must be an array")
    if key == "nodes" and not items:
        raise ValueError("nodes must contain at least one node")
    for index, item in enumerate(items):
        path = f"{key}[{index}]"
        if not isinstance(item, dict):
            raise ValueError(f"{path} must be an object")
        cell_id = xml_text(item.get("id"), f"{path}.id")
        if not cell_id.strip():
            raise ValueError(f"{path}.id must contain a non-blank ID")
        if cell_id in used_ids:
            raise ValueError(f"{path}.id {cell_id!r} is already in use")
        used_ids.add(cell_id)
        yield path, cell_id, item


def reference(value, field, known_ids, kind):
    cell_id = xml_text(value, field)
    if cell_id not in known_ids:
        raise ValueError(f"{field} refers to unknown {kind} ID {cell_id!r}")
    return cell_id


def select(value, field, choices):
    if not isinstance(value, str) or value not in choices:
        raise ValueError(f"{field} must be one of {', '.join(choices)}")
    return choices[value]


def add_vertex(root, item, path, cell_id, parent, style):
    cell = ET.SubElement(root, "mxCell", id=cell_id, value=xml_text(item.get("label"), f"{path}.label"),
                         style=style, vertex="1", parent=parent)
    geometry = {key: str(number(item.get(key), f"{path}.{key}")) for key in ("x", "y")}
    ET.SubElement(cell, "mxGeometry", {**geometry, **dimensions(item, path), "as": "geometry"})


def point(value, field):
    if not isinstance(value, list) or len(value) != 2:
        raise ValueError(f"{field} must be an [x, y] pair")
    return {"x": str(number(value[0], f"{field}[0]")), "y": str(number(value[1], f"{field}[1]"))}


def add_edge(root, edge, path, cell_id, node_ids):
    source = reference(edge.get("source"), f"{path}.source", node_ids, "node")
    target = reference(edge.get("target"), f"{path}.target", node_ids, "node")
    label = xml_text(edge.get("label"), f"{path}.label")
    style = EDGE_STYLE + select(edge.get("kind"), f"{path}.kind", EDGE_ENDINGS)
    for end in ("exit", "entry"):
        if end in edge:
            x, y = select(edge[end], f"{path}.{end}", SIDES)
            style += f"{end}X={x};{end}Y={y};"
    cell = ET.SubElement(root, "mxCell", id=cell_id, value=label, style=style, edge="1",
                         parent="1", source=source, target=target)
    geometry = ET.SubElement(cell, "mxGeometry", {"relative": "1", "as": "geometry"})
    if "label_position" in edge:
        position = number(edge["label_position"], f"{path}.label_position")
        if not -1 <= position <= 1:
            raise ValueError(f"{path}.label_position must be between -1 and 1")
        geometry.set("x", str(position))
    via = edge.get("via", [])
    if not isinstance(via, list):
        raise ValueError(f"{path}.via must be an array of [x, y] pairs")
    if via:
        points = ET.SubElement(geometry, "Array", {"as": "points"})
        for index, value in enumerate(via):
            ET.SubElement(points, "mxPoint", point(value, f"{path}.via[{index}]"))
    if "label_offset" in edge:
        offset = point(edge["label_offset"], f"{path}.label_offset")
        ET.SubElement(geometry, "mxPoint", {**offset, "as": "offset"})


def render_plan(plan) -> bytes:
    """Validate the diagram fields and serialize an uncompressed mxGraph model."""
    if not isinstance(plan, dict):
        raise ValueError("the plan must be an object")
    title = xml_text(plan.get("title"), "title")
    page = plan.get("page")
    if not isinstance(page, dict):
        raise ValueError("page must be an object with width and height")
    size = dimensions(page, "page")

    document = ET.Element("mxfile", compressed="false")
    diagram = ET.SubElement(document, "diagram", id="page-1", name=title)
    model = ET.SubElement(diagram, "mxGraphModel", grid="1", gridSize="10", guides="1",
                          page="1", pageScale="1", pageWidth=size["width"],
                          pageHeight=size["height"], background="#ffffff")
    root = ET.SubElement(model, "root")
    ET.SubElement(root, "mxCell", id="0")
    ET.SubElement(root, "mxCell", id="1", parent="0")
    used_ids = {"0", "1"}

    group_colors = {}
    for index, (path, cell_id, group) in enumerate(records(plan, "groups", used_ids)):
        lane_colors, node_colors = LANE_PALETTES[index % len(LANE_PALETTES)]
        add_vertex(root, group, path, cell_id, "1", LANE_STYLE + lane_colors)
        group_colors[cell_id] = node_colors

    node_ids = set()
    for path, cell_id, node in records(plan, "nodes", used_ids):
        parent, colors = "1", UNGROUPED_COLORS
        if "group" in node:
            parent = reference(node["group"], f"{path}.group", group_colors, "group")
            colors = group_colors[parent]
        shape = select(node.get("shape", "box"), f"{path}.shape", SHAPES)
        add_vertex(root, node, path, cell_id, parent, shape + NODE_STYLE + colors)
        node_ids.add(cell_id)

    for path, cell_id, edge in records(plan, "edges", used_ids):
        add_edge(root, edge, path, cell_id, node_ids)

    ET.indent(document, space="  ")
    return ET.tostring(document, encoding="utf-8", xml_declaration=True) + b"\n"


def reject_constant(token):
    raise ValueError(f"{token} is not a JSON number")


UNSUPPORTED_LINK_ERRORS = {
    getattr(errno, name) for name in ("EPERM", "ENOSYS", "ENOTSUP", "EOPNOTSUPP")
    if hasattr(errno, name)
}


def link_or_copy_exclusive(staged: Path, destination: Path) -> None:
    try:
        os.link(staged, destination)
        return
    except OSError as exc:
        if exc.errno not in UNSUPPORTED_LINK_ERRORS:
            raise

    created = None
    try:
        with staged.open("rb") as source, destination.open("xb") as target:
            created = os.fstat(target.fileno())
            shutil.copyfileobj(source, target)
    except OSError:
        # A failed open owns nothing. A replacement or an unidentifiable file must survive.
        if created is not None and created.st_ino:
            try:
                if os.path.samestat(created, destination.lstat()):
                    destination.unlink()
            except FileNotFoundError:
                pass
        raise


def write_drawio(input_path: Path, output_path: Path, *, force=False) -> None:
    if output_path.exists() and input_path.samefile(output_path):
        raise ValueError("input and output refer to the same file")
    try:
        plan = json.loads(input_path.read_text(encoding="utf-8-sig"), parse_constant=reject_constant)
    except (ValueError, RecursionError) as exc:
        raise ValueError(f"invalid JSON in {input_path}: {exc}") from exc
    data = render_plan(plan)

    # Stage beside the destination so link and rename can publish the finished file atomically.
    with tempfile.TemporaryDirectory(dir=output_path.parent, prefix=".drawio-") as staging:
        staged = Path(staging) / "page.drawio"
        staged.write_bytes(data)
        if force:
            os.replace(staged, output_path)
            return
        try:
            if os.name == "nt":
                os.rename(staged, output_path)  # Windows rename refuses an existing destination.
            else:
                link_or_copy_exclusive(staged, output_path)
        except FileExistsError as exc:
            raise FileExistsError(f"output already exists: {output_path} (use --force to replace it)") from exc


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, metavar="INPUT.json")
    parser.add_argument("output", type=Path, metavar="OUTPUT.drawio")
    parser.add_argument("--force", action="store_true", help="replace an existing output file")
    args = parser.parse_args(argv)
    try:
        write_drawio(args.input, args.output, force=args.force)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
