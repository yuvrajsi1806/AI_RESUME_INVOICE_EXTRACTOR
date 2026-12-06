from pydantic import BaseModel, Field
from typing import Optional


class ResumeData(BaseModel):

    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

    skills: list[str] = Field(default_factory=list)
    education: list[str] = Field(default_factory=list)
    experience: list[str] = Field(default_factory=list)


class InvoiceData(BaseModel):

    invoice_number: Optional[str] = None
    invoice_date: Optional[str] = None
    vendor_name: Optional[str] = None
    customer_name: Optional[str] = None
    currency: Optional[str] = None

    subtotal: Optional[float] = None
    tax: Optional[float] = None
    total: Optional[float] = None

    line_items: list[str] = Field(default_factory=list)