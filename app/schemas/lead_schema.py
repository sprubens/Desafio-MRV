from pydantic import BaseModel, EmailStr
from typing import Optional


class LeadOut(BaseModel):
    id: int
    contact_first_name: str
    contact_last_name: str
    contact_phone: Optional[str]
    contact_email: Optional[EmailStr]
    date_created: str
    suburb: Optional[str]
    category: Optional[str]
    description: Optional[str]
    price: float
    original_price: Optional[float] = None
    status: str

    class Config:
        orm_mode = True
