# /// script
# requires-python = ">=3.10"
# dependencies = ["doconda"]
# ///
"""Edit a contract with tracked changes, and update the clause references the edit moves.

Needs DOCONDA_API_KEY. Costs €0.20 and takes one or two minutes.
Run: uv run python/word_tracked_changes/tracked_changes.py   (or: pip install doconda)
"""

from pathlib import Path

from doconda import Doconda

HERE = Path(__file__).parent
PROMPT = (
    "With tracked changes: change the notice period in clause 3.2 from 30 to 60 days, add a confidentiality clause "
    "after clause 4 that lasts three years after the agreement ends, and raise the maintenance price to €1,350 a month. "
    "Update the references to clauses whose number changes."
)

doconda = Doconda()
file = doconda.files.upload(HERE / "agreement.docx")
edited = doconda.documents.create(operation="edit", file=file["id"], prompt=PROMPT, quality="standard")
if edited["status"] not in ("ready", "failed"):
    edited = doconda.documents.wait(edited["id"])
if edited["status"] == "failed":
    raise SystemExit(f"The edit failed: {edited['error']}")

for change in doconda.documents.report(edited["id"])["changes"]:
    print(change["change"], change["before"], "→", change["after"])
Path("agreement-edited.docx").write_bytes(doconda.documents.download(edited["id"], "docx"))
