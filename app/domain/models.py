from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from app.domain.enums import LeadStatus


@dataclass
class Lead:
    id: int
    contact_first_name: str
    contact_last_name: str
    contact_phone: Optional[str]
    contact_email: Optional[str]
    date_created: datetime
    suburb: Optional[str]
    category: Optional[str]
    description: Optional[str]
    price: float
    status: LeadStatus
