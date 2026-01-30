from pydantic import BaseModel
from datetime import datetime

class ExtractRequest(BaseModel):
    transcript: str

class Customer(BaseModel):
    full_name: str | None
    phone: str | None
    address: str | None
    city: str | None
    locality: str | None

class Interaction(BaseModel):
    summary: str
    created_at: datetime

class ExtractResponse(BaseModel):
    customer: Customer
    interaction: Interaction
