# /// script
# requires-python = ">=3.10"
# dependencies = ["openpyxl==3.1.5", "pillow"]
# ///
"""Count what is inside each workbook: the original, the one openpyxl saves, and the one Doconda edited.

Needs no key. Run: uv run python/edit_excel/compare.py
"""

import re
import tempfile
import warnings
import zipfile
from pathlib import Path

import openpyxl

HERE = Path(__file__).parent
COUNTS = {
    "Formulas": r"<c [^>]*><f[ >]",
    "Formulas with their result": r"</f><v>[^<]",
    "Charts": r"<(?:c:)?chartSpace",
    "Sparklines": r"<x14:sparkline>",
    "Excel 2010 data bars": r"<x14:dataBar",
    "Text box": r"Figures before tax",
    "Conditional formats": r"<conditionalFormatting",
    "Drop-down lists": r"<dataValidation ",
    "Cell comments": r"<comment ",
    "Protected sheets": r"<sheetProtection",
    "Page header": r"Confidential",
}


def count(path: Path) -> list[int]:
    with zipfile.ZipFile(path) as z:
        xml = "".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith(".xml"))
    return [len(re.findall(pattern, xml)) for pattern in COUNTS.values()]


with tempfile.TemporaryDirectory() as tmp:
    saved = Path(tmp) / "openpyxl.xlsx"
    warnings.simplefilter("ignore")
    book = openpyxl.load_workbook(HERE / "sales.xlsx")
    book["Sales"]["C4"] = 15900
    book.save(saved)
    columns = [count(HERE / "sales.xlsx"), count(saved), count(HERE / "sales-edited.xlsx")]

print(f"{'':28}{'original':>10}{'openpyxl':>10}{'Doconda':>10}")
for name, *values in zip(COUNTS, *columns, strict=True):
    print(f"{name:28}" + "".join(f"{v:>10}" for v in values))
