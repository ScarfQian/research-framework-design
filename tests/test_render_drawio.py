"""Tests for the native XML writer and its command-line entry point."""

from concurrent.futures import ThreadPoolExecutor
import errno
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import xml.etree.ElementTree as ET


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "render_drawio.py"
spec = importlib.util.spec_from_file_location("render_drawio", SCRIPT)
writer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(writer)


def vertex(cell_id, label, x, y, width, height, **extra):
    return dict(id=cell_id, label=label, x=x, y=y, width=width, height=height, **extra)


def plan():
    return {
        "title": "Workshop <A & B>",
        "page": {"width": 840, "height": 400},
        "groups": [
            vertex("collect", "Collect", 20, 30, 210, 290),
            vertex("check", "Check", 290, 30, 210, 290),
            vertex("record", "Record", 560, 30, 210, 290),
        ],
        "nodes": [
            vertex("A&B", '<b>First</b> & "二"\nLine 2', 12, 54, 140, 60, group="collect"),
            vertex("B", "Ready?", 30, 52, 120, 80, group="check", shape="decision"),
            vertex("C", "Observations", 20, 72, 160, 70, group="record", shape="note"),
            vertex("D", "Revise draft", 12, 190, 140, 60, group="collect"),
            vertex("free", "Independent", 465.5, 330, 120, 50),
        ],
        "edges": [
            {"id": "forward", "source": "A&B", "target": "B", "kind": "handoff",
             "label": "Input <v2>", "exit": "right", "entry": "left",
             "via": [[250, 114], [250, 122.5]], "label_position": -0.25,
             "label_offset": [0, -13]},
            {"id": "back", "source": "D", "target": "A&B", "kind": "feedback",
             "label": "Recheck", "exit": "top", "entry": "bottom", "label_offset": [39, 0]},
        ],
    }


def cells(document):
    return {cell.get("id"): cell for cell in document.findall("./diagram/mxGraphModel/root/mxCell")}


def style(cell):
    result = {}
    for token in cell.get("style").split(";"):
        if token:
            key, _, value = token.partition("=")
            result[key] = value
    return result


class DiagramTests(unittest.TestCase):
    def test_native_page_vertices_and_local_coordinates(self):
        data = plan()
        document = ET.fromstring(writer.render_plan(data))
        self.assertEqual(document.tag, "mxfile")
        self.assertEqual(len(document.findall("diagram")), 1)
        diagram = document.find("diagram")
        self.assertEqual(diagram.get("name"), data["title"])
        model = diagram.find("mxGraphModel")
        self.assertEqual((model.get("pageWidth"), model.get("pageHeight")), ("840", "400"))
        graph = cells(document)
        self.assertEqual(graph["1"].get("parent"), "0")
        for item in data["groups"] + data["nodes"]:
            with self.subTest(cell=item["id"]):
                cell = graph[item["id"]]
                self.assertEqual(cell.get("vertex"), "1")
                self.assertEqual(cell.get("parent"), item.get("group", "1"))
                self.assertEqual(cell.get("value"), item["label"])
                self.assertEqual(style(cell)["html"], "0")
                box = cell.find("mxGeometry[@as='geometry']")
                for key in ("x", "y", "width", "height"):
                    self.assertEqual(float(box.get(key)), item[key])
        for lane, color in zip(data["groups"], ("#DCEDE7", "#DEE9F4", "#F3E8D6")):
            lane_style = style(graph[lane["id"]])
            self.assertIn("swimlane", lane_style)
            self.assertEqual(lane_style["fillColor"], color)
        self.assertEqual(style(graph["A&B"])["rounded"], "1")
        self.assertIn("rhombus", style(graph["B"]))
        self.assertEqual(style(graph["C"])["shape"], "note")

    def test_root_edges_ports_waypoints_and_relative_label_geometry(self):
        graph = cells(ET.fromstring(writer.render_plan(plan())))
        edge = graph["forward"]
        self.assertEqual((edge.get("source"), edge.get("target"), edge.get("value")),
                         ("A&B", "B", "Input <v2>"))
        self.assertEqual(style(edge)["edgeStyle"], "orthogonalEdgeStyle")
        for cell_id in ("forward", "back"):
            self.assertEqual((graph[cell_id].get("edge"), graph[cell_id].get("parent")), ("1", "1"))
        geometry = edge.find("mxGeometry[@relative='1']")
        self.assertEqual(geometry.get("x"), "-0.25")
        points = geometry.findall("Array[@as='points']/mxPoint")
        self.assertEqual([(p.get("x"), p.get("y")) for p in points], [("250", "114"), ("250", "122.5")])
        self.assertEqual(geometry.find("mxPoint[@as='offset']").attrib,
                         {"as": "offset", "x": "0", "y": "-13"})
        back = graph["back"]
        self.assertEqual((back.get("source"), back.get("target")), ("D", "A&B"))
        self.assertEqual(back.find("mxGeometry/mxPoint[@as='offset']").get("x"), "39")
        self.assertIsNone(back.find("mxGeometry/Array"))

    def test_direction_for_each_relation_and_all_four_ports(self):
        data = plan()
        endings = {"handoff": "block", "sequence": "block", "feedback": "block",
                   "association": "none", "comparison": "none", "membership": "none", "hypothesis": "none"}
        ports = {"top": ("0.5", "0"), "right": ("1", "0.5"), "bottom": ("0.5", "1"), "left": ("0", "0.5")}
        sides = list(ports)
        data["edges"] = [
            {"id": kind, "source": "C", "target": "A&B", "label": "C → A", "kind": kind,
             "exit": sides[i % 4], "entry": sides[(i + 2) % 4]}
            for i, kind in enumerate(endings)
        ]
        graph = cells(ET.fromstring(writer.render_plan(data)))
        for edge in data["edges"]:
            kind = edge["kind"]
            with self.subTest(kind=kind):
                cell = graph[kind]
                self.assertEqual((cell.get("source"), cell.get("target")), ("C", "A&B"))
                appearance = style(cell)
                self.assertEqual((appearance["startArrow"], appearance["endArrow"]), ("none", endings[kind]))
                self.assertEqual(appearance.get("dashed", "0"), "1" if kind == "hypothesis" else "0")
                for end in ("exit", "entry"):
                    self.assertEqual((appearance[end + "X"], appearance[end + "Y"]), ports[edge[end]])

    def test_minimal_plan_is_stable_and_annotations_are_private(self):
        data = {"title": "One", "page": {"width": 150, "height": 100},
                "nodes": [vertex("solo", "A & B", 10, 20, 90, 45)]}
        minimal = writer.render_plan(data)
        self.assertEqual(set(cells(ET.fromstring(minimal))), {"0", "1", "solo"})
        data = plan()
        original = writer.render_plan(data)
        data.update(purpose="Working notes", sources=["Private source"])
        data["nodes"][0]["evidence"] = "Private node annotation"
        data["edges"][0]["evidence"] = "Private edge annotation"
        self.assertEqual(writer.render_plan(data), original)
        self.assertFalse({"host", "agent", "modified", "etag"} & ET.fromstring(original).attrib.keys())

    def test_invalid_fields_identify_their_location(self):
        cases = [
            (("page", "width"), 0, "page.width"),
            (("nodes", 0, "height"), -2, "nodes[0].height"),
            (("nodes", 0, "x"), True, "nodes[0].x"),
            (("groups", 1, "y"), float("inf"), "groups[1].y"),
            (("nodes", 0, "width"), 10 ** 400, "nodes[0].width"),
            (("nodes", 0, "group"), "free", "nodes[0].group"),
            (("nodes", 0, "shape"), [], "nodes[0].shape"),
            (("groups", 0, "id"), "0", "groups[0].id"),
            (("edges", 0, "id"), "1", "edges[0].id"),
            (("nodes", 0, "id"), "check", "nodes[0].id"),
            (("edges", 1, "id"), "forward", "edges[1].id"),
            (("nodes", 0, "id"), "  ", "nodes[0].id"),
            (("edges", 0, "target"), "missing", "edges[0].target"),
            (("edges", 0, "source"), ["B"], "edges[0].source"),
            (("edges", 0, "kind"), "causes", "edges[0].kind"),
            (("edges", 0, "exit"), "up", "edges[0].exit"),
            (("edges", 0, "entry"), None, "edges[0].entry"),
            (("edges", 0, "via"), "250,10", "edges[0].via"),
            (("edges", 0, "via"), [[2]], "edges[0].via[0]"),
            (("edges", 0, "label_offset"), [float("nan"), 0], "edges[0].label_offset[0]"),
            (("edges", 0, "label_position"), 1.01, "edges[0].label_position"),
            (("nodes", 0, "label"), "bad\x00text", "nodes[0].label"),
            (("title",), None, "title"),
            (("groups",), {}, "groups"),
            (("edges",), [None], "edges[0]"),
            (("nodes",), [], "nodes"),
        ]
        for keys, value, location in cases:
            with self.subTest(location=location, value=value):
                data = plan()
                parent = data
                for key in keys[:-1]:
                    parent = parent[key]
                parent[keys[-1]] = value
                with self.assertRaises(ValueError) as error:
                    writer.render_plan(data)
                self.assertIn(location, str(error.exception))
        for key in ("title", "page", "nodes"):
            with self.subTest(missing=key):
                data = plan()
                del data[key]
                with self.assertRaisesRegex(ValueError, key):
                    writer.render_plan(data)


class CommandLineTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.source = self.directory / "input plan.json"
        self.output = self.directory / "output page.drawio"
        self.source.write_text(json.dumps(plan(), ensure_ascii=False), encoding="utf-8")

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPT), *map(str, args)],
                              cwd=self.directory, capture_output=True, text=True)

    def assert_failure(self, result, message):
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(message, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_create_protect_and_force(self):
        result = self.cli(self.source, self.output)
        self.assertEqual(result.returncode, 0, result.stderr)
        expected = writer.render_plan(plan())
        self.assertEqual(self.output.read_bytes(), expected)
        self.output.write_bytes(b"existing diagram")
        self.assert_failure(self.cli(self.source, self.output), "--force")
        self.assertEqual(self.output.read_bytes(), b"existing diagram")
        result = self.cli(self.source, self.output, "--force")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.output.read_bytes(), expected)
        self.assertEqual(set(self.directory.iterdir()), {self.source, self.output})

    @unittest.skipIf(os.name == "nt", "Windows uses non-replacing rename")
    def test_exclusive_create_when_hard_links_are_unsupported(self):
        before = self.source.read_bytes()
        unsupported = OSError(getattr(errno, "EOPNOTSUPP", errno.EPERM), "hard links unavailable")
        with mock.patch.object(writer.os, "link", side_effect=unsupported):
            writer.write_drawio(self.source, self.output)
            self.assertEqual(self.output.read_bytes(), writer.render_plan(plan()))
            self.output.write_bytes(b"existing diagram")
            with self.assertRaisesRegex(FileExistsError, "--force"):
                writer.write_drawio(self.source, self.output)
            self.assertEqual(self.output.read_bytes(), b"existing diagram")
            self.output.unlink()

            for replaced in (False, True):
                with self.subTest(replaced_during_copy=replaced):
                    def fail_during_copy(source, target):
                        target.write(source.read(12))
                        target.flush()
                        if replaced:
                            other = self.directory / "replacement"
                            other.write_bytes(b"concurrent writer")
                            other.replace(self.output)
                        raise OSError(errno.ENOSPC, "volume full")

                    with mock.patch.object(writer.shutil, "copyfileobj", side_effect=fail_during_copy):
                        with self.assertRaisesRegex(OSError, "volume full"):
                            writer.write_drawio(self.source, self.output)
                    if replaced:
                        self.assertEqual(self.output.read_bytes(), b"concurrent writer")
                    else:
                        self.assertFalse(self.output.exists())
        with mock.patch.object(writer.os, "link", side_effect=OSError(errno.EIO, "link I/O error")):
            unused = self.directory / "unused.drawio"
            with self.assertRaisesRegex(OSError, "link I/O error"):
                writer.write_drawio(self.source, unused)
            self.assertFalse(unused.exists())
        self.assertEqual(self.source.read_bytes(), before)
        self.assertEqual(set(self.directory.iterdir()), {self.source, self.output})

    def test_invalid_input_and_io_errors_preserve_existing_output(self):
        self.output.write_bytes(b"keep")
        bad = plan()
        bad["nodes"][0]["width"] = 0
        for content, error in [("{", "invalid JSON"), ("[NaN]", "JSON number"),
                               (json.dumps(bad), "nodes[0].width")]:
            with self.subTest(error=error):
                self.source.write_text(content, encoding="utf-8")
                self.assert_failure(self.cli(self.source, self.output, "--force"), error)
                self.assertEqual(self.output.read_bytes(), b"keep")
        self.assert_failure(self.cli(self.directory / "missing.json", self.output, "--force"), "missing.json")
        self.source.write_text(json.dumps(plan()), encoding="utf-8")
        self.assert_failure(self.cli(self.source, self.directory / "missing" / "page.drawio"), "missing")
        with mock.patch.object(writer.os, "replace", side_effect=PermissionError("publication denied")):
            with self.assertRaisesRegex(PermissionError, "publication denied"):
                writer.write_drawio(self.source, self.output, force=True)
        self.assertEqual(self.output.read_bytes(), b"keep")
        self.assertEqual(set(self.directory.iterdir()), {self.source, self.output})

    def test_force_refuses_the_input(self):
        before = self.source.read_bytes()
        self.assert_failure(self.cli(self.source, self.source, "--force"), "same file")
        self.assertEqual(self.source.read_bytes(), before)

    def test_force_refuses_input_aliases(self):
        before = self.source.read_bytes()
        for link in (os.link, os.symlink):
            with self.subTest(link=link.__name__):
                try:
                    link(self.source, self.output)
                except (OSError, NotImplementedError) as exc:
                    self.skipTest(f"filesystem does not support this link: {exc}")
                self.assert_failure(self.cli(self.source, self.output, "--force"), "same file")
                self.assertEqual(self.source.read_bytes(), before)
                self.assertTrue(self.output.samefile(self.source))
                self.output.unlink()

    def test_two_writers_publish_one_complete_winner(self):
        other = self.directory / "second.json"
        second = dict(plan(), title="Second writer")
        other.write_text(json.dumps(second), encoding="utf-8")
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda source: self.cli(source, self.output), [self.source, other]))
        winners = [i for i, result in enumerate(results) if result.returncode == 0]
        self.assertEqual(len(winners), 1, [result.stderr for result in results])
        winner = winners[0]
        self.assert_failure(results[1 - winner], "--force")
        self.assertEqual(self.output.read_bytes(), writer.render_plan([plan(), second][winner]))


if __name__ == "__main__":
    unittest.main()
