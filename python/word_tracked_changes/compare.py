# /// script
# requires-python = ">=3.10"
# dependencies = ["python-docx==1.2.0"]
# ///
"""Reject every tracked change and compare with the original: python-docx against Doconda.

Needs no key. Run: uv run python/word_tracked_changes/compare.py
"""

import re
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn

HERE = Path(__file__).parent
ORIGINAL = HERE / "agreement.docx"


def edit_with_python_docx(path: Path) -> None:
    doc = Document(ORIGINAL)
    for p in doc.paragraphs:
        for run in p.runs:
            run.text = run.text.replace("30 days’", "60 days’") if "30 days’" in run.text else run.text
        if p.text == "Liability":
            p.insert_paragraph_before("Confidentiality", style="Heading 1")
            p.insert_paragraph_before("Each party will keep the other’s information confidential.", style="Clause")
    doc.tables[0].cell(1, 2).text = "€1,350"
    doc.save(path)


def paragraphs(path: Path, *, reject: str | None = None) -> list[str]:
    """Text of each paragraph as it reads once the changes of `reject` are rejected."""
    lines, pending = [], ""
    for p in Document(path).element.body.iter(qn("w:p")):
        text = pending
        for node in p.iter(qn("w:t"), qn("w:delText")):
            inserted = any(a.tag == qn("w:ins") and a.get(qn("w:author")) == reject for a in node.iterancestors())
            if not inserted:
                text += node.text or ""
        mark = p.find(f"{qn('w:pPr')}/{qn('w:rPr')}/{qn('w:ins')}")
        if mark is not None and mark.get(qn("w:author")) == reject:
            pending = text
            continue
        lines.append(text)
        pending = ""
    return lines


def describe(path: Path) -> list[object]:
    with zipfile.ZipFile(ORIGINAL) as a, zipfile.ZipFile(path) as b:
        xml = b.read("word/document.xml").decode()
        same = sum(a.read(n) == b.read(n) for n in a.namelist() if n in b.namelist())
        total = len(a.namelist())
    authors = re.findall(r'<w:(?:ins|del) [^>]*w:author="([^"]+)"', xml)
    clause = next(t for t in paragraphs(path) if "wilful misconduct" in t)
    return [
        authors.count("Doconda"),
        authors.count("Laura Vidal"),
        "yes" if paragraphs(path, reject="Doconda") == paragraphs(ORIGINAL) else "no",
        "6" if re.search(r"clause 5?6 ", clause) else "5",
        f"{same} of {total}",
    ]


ROWS = [
    "Tracked changes by the editor",
    "Tracked changes by Laura, kept",
    "Rejecting them gives the original",
    "Reference to Liability, now clause 6",
    "Internal files left identical",
]

with tempfile.TemporaryDirectory() as tmp:
    saved = Path(tmp) / "python-docx.docx"
    edit_with_python_docx(saved)
    columns = [describe(saved), describe(HERE / "agreement-edited.docx")]

print(f"{'':40}{'python-docx':>12}{'Doconda':>12}")
for name, *values in zip(ROWS, *columns, strict=True):
    print(f"{name:40}" + "".join(f"{v!s:>12}" for v in values))
