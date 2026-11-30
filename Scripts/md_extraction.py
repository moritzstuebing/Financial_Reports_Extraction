import pymupdf
from pathlib import Path
import pymupdf4llm


# Make sure to always save the reports to the Reports folder
reports_path = Path(__file__).parent.parent / "Reports"
report_name = input("Give the report name (including .pdf)")

assert isinstance(report_name, str)

report = reports_path / report_name


md_text = pymupdf4llm.to_markdown(str(report))

(reports_path / "output.md").write_text(md_text, encoding="utf-8")