# /// script
# requires-python = ">=3.10"
# dependencies = ["doconda"]
# ///
"""Add a month to a workbook and keep its formulas, charts, sparklines and formatting.

Needs DOCONDA_API_KEY. Costs €0.20 and takes one or two minutes.
Run: uv run python/edit_excel/edit_excel.py   (or: pip install doconda)
"""

from pathlib import Path

from doconda import Doconda

HERE = Path(__file__).parent
PROMPT = (
    "In the Sales sheet, add a May column after April with these sales: North 16,900, South 20,100, "
    "Centre 14,300, East 18,700, West 11,200. Update the totals, the share and the trend to include May, "
    "and add May to the charts."
)

doconda = Doconda()
file = doconda.files.upload(HERE / "sales.xlsx")
edited = doconda.documents.create(operation="edit", file=file["id"], prompt=PROMPT, quality="standard")
if edited["status"] not in ("ready", "failed"):
    edited = doconda.documents.wait(edited["id"])
if edited["status"] == "failed":
    raise SystemExit(f"The edit failed: {edited['error']}")

for change in doconda.documents.report(edited["id"])["changes"]:
    print(change["change"], change["before"], "→", change["after"])
Path("sales-edited.xlsx").write_bytes(doconda.documents.download(edited["id"], "xlsx"))
