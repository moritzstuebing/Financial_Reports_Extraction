from schemas import Report
import os
from dotenv import load_dotenv
from google import genai
from pathlib import Path

load_dotenv()
md_file = Path(__file__).resolve().parent.parent / "Reports/output.md"
client = genai.Client()

resp = client.models.generate_content(model="gemini-3.8-flash",
                                      contents=f"Extract all KPIs from this markdown file \n "
                                      f"{md_file}",
                                      config={"response_mime_type" : "application/json",
                                              "response_schema" : Report})

report = Report.model_validate_json(resp.text)

print(report)