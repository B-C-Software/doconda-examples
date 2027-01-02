# /// script
# requires-python = ">=3.10"
# dependencies = ["doconda"]
# ///
"""Update a monthly presentation: its chart, table, key figures and notes, and one new slide.

Needs DOCONDA_API_KEY. Costs €0.20 and takes one or two minutes.
Run: uv run python/update_powerpoint/update_powerpoint.py   (or: pip install doconda)
"""

from pathlib import Path

from doconda import Doconda

HERE = Path(__file__).parent
PROMPT = (
    "Update this review to May 2026. May sales: North 16,900, South 20,100, Centre 14,300, East 18,700, West 11,200. "
    "Add May to the chart, and update the titles of the slides, the key figures, the table (April against May) and the notes that "
    'depend on them. After the table, add a slide called "Stores to watch" with three points: North and East sold less '
    "than in April, West had its best month, and South still sells the most. Leave the other slides as they are."
)

doconda = Doconda()
file = doconda.files.upload(HERE / "review.pptx")
edited = doconda.documents.create(operation="edit", file=file["id"], prompt=PROMPT, quality="standard")
if edited["status"] not in ("ready", "failed"):
    edited = doconda.documents.wait(edited["id"])
if edited["status"] == "failed":
    raise SystemExit(f"The edit failed: {edited['error']}")

for change in doconda.documents.report(edited["id"])["changes"]:
    print(change["change"], change["before"], "→", change["after"])
Path("review-edited.pptx").write_bytes(doconda.documents.download(edited["id"], "pptx"))
