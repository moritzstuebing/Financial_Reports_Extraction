from pydantic import BaseModel, Field
from typing import Literal
import datetime

class KPI(BaseModel):
    name: str
    value: float = Field(
                        description="The value of the KPI. Any value given in brackets is " \
                        "negative, so convert as such.")
    units: Literal['units', 'hundreds', 'thousands', 'millions', 'billions'] = Field(description="Units/Scale of the KPI.")
    currency: str = Field(pattern=r'^[A-Z]{3}$',
                          description="The currency of the given KPI.")
    period: str = Field(pattern=r'^(Q[1-4]|H[1-2]|FY) \d{4}$', description="Period of the provided KPI. For example: 'Q2 2025' or 'FY 2023'")

class Report(BaseModel):
    id: str = Field(pattern=r'^[A-Z]{3}$', description="First three letters of company name")
    company: str = Field(description="Name of company who's report we are reading")
    report_name: str = Field(description="Name of report of the company")
    date: datetime.date = Field(description="Date of the report")
    kpis: list[KPI]
    



