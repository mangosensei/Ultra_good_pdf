from pathlib import Path

from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parents[1]
reader = PdfReader(ROOT / "Kridaz_Summer_Evaluation_Updated_Individual_Contributions.pdf")
writer = PdfWriter()

order = list(range(0, 21)) + [24] + list(range(21, 24)) + list(range(25, 38))
for idx in order:
    writer.add_page(reader.pages[idx])

output = ROOT / "output" / "Kridaz_Reordered.pdf"
output.parent.mkdir(parents=True, exist_ok=True)
with output.open("wb") as f:
    writer.write(f)