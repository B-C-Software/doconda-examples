# /// script
# requires-python = ">=3.10"
# dependencies = ["python-pptx==1.0.2"]
# ///
"""Show what the edit changed in the presentation and what it left alone.

Needs no key. Run: uv run python/update_powerpoint/compare.py
"""

import re
import zipfile
from pathlib import Path

from pptx import Presentation

HERE = Path(__file__).parent
FILES = [HERE / "review.pptx", HERE / "review-edited.pptx"]


def describe(path: Path) -> dict[str, object]:
    with zipfile.ZipFile(path) as z:
        xml = {n: z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith(".xml")}
    slides = Presentation(path).slides
    chart = next(s.chart for slide in slides for s in slide.shapes if s.has_chart)
    table = next(s.table for slide in slides for s in slide.shapes if s.has_table)
    return {
        "Slides": len(slides),
        "Months in the chart": len(list(chart.plots[0].categories)),
        "Total row": " ".join(c.text for c in table.rows[len(table.rows) - 1].cells),
        "Slides with notes": sum(s.has_notes_slide for s in slides),
        "Slides listed in a section": xml["ppt/presentation.xml"].count("<p14:sldId "),
        "Slides with animation": sum("<p:timing" in v for k, v in xml.items() if re.match(r"ppt/slides/slide\d", k)),
    }


before, after = (describe(f) for f in FILES)
for name in before:
    print(f"{name:28}{before[name]!s:>32}{after[name]!s:>32}")

with zipfile.ZipFile(FILES[0]) as a, zipfile.ZipFile(FILES[1]) as b:
    changed = [n for n in a.namelist() if n not in b.namelist() or a.read(n) != b.read(n)]
    print(f"\n{len(a.namelist()) - len(changed)} of {len(a.namelist())} internal files are identical. Changed:")
print("\n".join(f"  {n}" for n in changed))
