#!/usr/bin/env python3
"""Validate local documentation links, diagram sources, and assignment Q&A counts."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
ASSIGNMENTS = (
    "01-problem-statement",
    "02-software-requirements-specification",
    "03-data-flow-diagram",
    "04-entity-relationship-diagram",
    "05-configuration-and-risk-management",
    "06-uml-use-case-diagram",
)
DIAGRAMS = (
    "dfd-level-0",
    "dfd-level-1",
    "exam-registration-er",
    "risk-matrix",
    "exam-registration-use-case",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
QUESTION_RE = re.compile(r"^\*\*Q\d+\.", re.MULTILINE)


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_markdown_links() -> int:
    checked = 0
    for markdown in sorted(ROOT.rglob("*.md")):
        if ".git" in markdown.parts:
            continue
        text = markdown.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(text):
            target = raw_target.split(maxsplit=1)[0].strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or target.startswith("#"):
                continue
            relative = unquote(parsed.path)
            if not relative:
                continue
            resolved = (markdown.parent / relative).resolve()
            if not resolved.exists():
                fail(f"{markdown.relative_to(ROOT)} links to missing target {target!r}")
            checked += 1
    return checked


def validate_diagrams() -> int:
    graphs: dict[str, dict[str, ET.Element]] = {}
    for stem in DIAGRAMS:
        svg = ROOT / "assets" / "diagrams" / f"{stem}.svg"
        drawio = ROOT / "assets" / "source" / f"{stem}.drawio"
        if not svg.is_file() or not drawio.is_file():
            fail(f"missing SVG/Draw.io pair for {stem}")
        try:
            svg_root = ET.parse(svg).getroot()
            drawio_root = ET.parse(drawio).getroot()
        except ET.ParseError as exc:
            fail(f"malformed diagram XML: {exc}")
        if svg_root.tag != "{http://www.w3.org/2000/svg}svg":
            fail(f"{svg.relative_to(ROOT)} is not an SVG document")
        if drawio_root.tag != "mxfile":
            fail(f"{drawio.relative_to(ROOT)} is not a Draw.io mxfile")
        if svg_root.find("{http://www.w3.org/2000/svg}title") is None:
            fail(f"{svg.relative_to(ROOT)} has no accessible title")
        graph_root = drawio_root.find(".//mxGraphModel/root")
        if graph_root is None:
            fail(f"{drawio.relative_to(ROOT)} has no editable graph model")
        graphs[stem] = {cell.get("id", ""): cell for cell in graph_root.findall("mxCell")}
    if len(list((ROOT / "assets" / "diagrams").glob("*.svg"))) != len(DIAGRAMS):
        fail("unexpected SVG count; expected exactly five canonical diagrams")
    if len(list((ROOT / "assets" / "source").glob("*.drawio"))) != len(DIAGRAMS):
        fail("unexpected Draw.io count; expected exactly five editable sources")

    def assert_edges(stem: str, expected: dict[tuple[str, str], str]) -> None:
        edges = graphs[stem]
        found = {
            (cell.get("source", ""), cell.get("target", "")): cell.get("value", "")
            for cell in edges.values()
            if cell.get("edge") == "1"
        }
        for pair, label in expected.items():
            if found.get(pair) != label:
                fail(f"{stem} missing or mislabelled edge {pair}: {label!r}")

    assert_edges("dfd-level-0", {
        ("student", "system"): "Registration, course selection",
        ("system", "student"): "Confirmation, status",
        ("admin", "system"): "Course setup, fees",
        ("system", "admin"): "Reports",
        ("system", "faculty"): "Class list",
    })
    assert_edges("dfd-level-1", {
        ("studentA", "p11"): "Personal details",
        ("p11", "studentA"): "Confirmation",
        ("studentA", "p12"): "Course selection",
        ("p12", "studentA"): "Enrollment status",
        ("adminA", "p12"): "Course offerings",
        ("p11", "d1"): "Student record",
        ("d1", "p14"): "Student data",
        ("p12", "d2"): "Course data",
        ("studentB", "p13"): "Payment details",
        ("p13", "studentB"): "Receipt",
        ("p13", "d3"): "Payment record",
        ("d3", "p14"): "Payment data",
        ("p14", "adminB"): "Reports",
        ("p14", "faculty"): "Class list",
    })
    expected_uml = {
        ("student", target): ""
        for target in ("register", "login", "apply", "payment", "reschedule", "result", "download")
    }
    expected_uml.update({
        ("admin", target): ""
        for target in ("verify", "upload", "approve", "manage")
    })
    expected_uml.update({
        ("gateway", "generate"): "",
        ("payment", "generate"): "",
    })
    assert_edges("exam-registration-use-case", expected_uml)
    er_values = {cell.get("value", "") for cell in graphs["exam-registration-er"].values()}
    if not {"STUDENT", "EXAM", "RESULT", "REGISTERS", "OBTAINS", "GENERATES"}.issubset(er_values):
        fail("ER Draw.io source is missing a source entity or relationship")
    matrix_values = {
        cell.get("id", ""): cell.get("value", "")
        for cell in graphs["risk-matrix"].values()
    }
    expected_matrix = {
        "r11": "LOW<br>1", "r12": "MEDIUM<br>4", "r13": "MEDIUM<br>6", "r14": "HIGH<br>10",
        "r21": "LOW<br>2", "r22": "MEDIUM<br>5", "r23": "HIGH<br>8", "r24": "EXTREME<br>11",
        "r31": "MEDIUM<br>3", "r32": "HIGH<br>7", "r33": "HIGH<br>9", "r34": "EXTREME<br>12",
    }
    if any(matrix_values.get(cell) != value for cell, value in expected_matrix.items()):
        fail("risk matrix cells differ from the source values/categories")
    return len(DIAGRAMS) * 2


def validate_assignments() -> int:
    for folder in ASSIGNMENTS:
        readme = ROOT / "assignments" / folder / "README.md"
        if not readme.is_file():
            fail(f"missing assignment note: {readme.relative_to(ROOT)}")
        count = len(QUESTION_RE.findall(readme.read_text(encoding="utf-8")))
        if not 8 <= count <= 12:
            fail(f"{readme.relative_to(ROOT)} has {count} viva questions; expected 8–12")
    osrs = (ROOT / "assignments" / ASSIGNMENTS[1] / "README.md").read_text(encoding="utf-8")
    for requirement in (
        "R1 | New Student Registration | High",
        "R2 | Student Login | High",
        "R3 | Search Course | High",
        "R4 | Register for a Course | High",
        "R5 | Drop a Course | High",
        "R6 | Fee Payment | High",
        "R7 | View/Download Registration Slip | Medium",
        "five courses (24 credits)",
        "four courses (18 credits)",
        "15 days",
        "500",
        "3 seconds",
        "99%",
        "daily",
        "latest two versions",
        "HTML5",
        "ERP",
    ):
        if requirement.casefold() not in osrs.casefold():
            fail(f"OSRS source requirement not documented: {requirement}")
    risk = (ROOT / "assignments" / ASSIGNMENTS[4] / "README.md").read_text(encoding="utf-8")
    for item in (
        "Windows 7/10", "J2EE", "MySQL Server", "NetBeans", "i3 or higher", "4 GB", "500 GB",
        "Staffing issues", "Server failure", "Payment failure", "Incorrect student details",
        "Software bugs", "Security issues", "Database errors", "Natural disasters",
        "Unexpected cyber attacks", "Power failure", "Unexpected server breakdown",
        "Epidemic or pandemic", "Network outages", "OK TO PROCEED", "TAKE MITIGATION EFFORTS",
        "SEEK SUPPORT", "PLACE EVENT ON HOLD",
    ):
        if item.casefold() not in risk.casefold():
            fail(f"SCM/risk source detail not documented: {item}")
    headings = re.findall(r"^## \d{2}\.", (ROOT / "README.md").read_text(encoding="utf-8"), re.MULTILINE)
    if len(headings) != 25:
        fail(f"root README has {len(headings)} numbered sections; expected 25")
    return len(ASSIGNMENTS)


def validate_pdf() -> None:
    pdfs = list((ROOT / "documents").glob("*.pdf"))
    if len(pdfs) != 1 or pdfs[0].name != "software-engineering-lab.pdf":
        fail("documents/ must contain exactly software-engineering-lab.pdf")
    data = pdfs[0].read_bytes()
    if not data.startswith(b"%PDF-") or b"%%EOF" not in data[-2048:]:
        fail("published PDF header or trailer is invalid")
    try:
        from pypdf import PdfReader
        page_count = len(PdfReader(str(pdfs[0])).pages)
    except ImportError:
        page_count = len(re.findall(rb"/Type\s*/Page(?!s)", data))
    if page_count != 13:
        fail(f"published PDF has {page_count} pages; expected exactly 13")


def main() -> None:
    links = validate_markdown_links()
    diagrams = validate_diagrams()
    assignments = validate_assignments()
    validate_pdf()
    print(
        f"Documentation checks passed: {links} local Markdown links, "
        f"{diagrams} diagram files, {assignments} assignment notes, and one PDF."
    )


if __name__ == "__main__":
    main()
