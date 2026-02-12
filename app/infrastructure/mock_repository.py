from typing import List, Optional
from datetime import datetime, timedelta
from app.domain.enums import LeadStatus


class MockLeadRepository:
    def __init__(self):
        # Seed with some mock leads
        now = datetime.utcnow()
        self.leads = [
            {
                "id": 1,
                "contact_first_name": "John",
                "contact_last_name": "Doe",
                "contact_phone": "999999999",
                "contact_email": "john@email.com",
                "date_created": now.replace(microsecond=0).isoformat() + "Z",
                "suburb": "Sydney",
                "category": "Plumbing",
                "description": "Fix leaking sink",
                "price": 600.00,
                "status": LeadStatus.INVITED.value,
            },
            {
                "id": 2,
                "contact_first_name": "Alice",
                "contact_last_name": "Smith",
                "contact_phone": "888888888",
                "contact_email": "alice@email.com",
                "date_created": (now - timedelta(days=1)).replace(microsecond=0).isoformat() + "Z",
                "suburb": "Melbourne",
                "category": "Electrician",
                "description": "Install light fixture",
                "price": 200.00,
                "status": LeadStatus.INVITED.value,
            },
            {
                "id": 3,
                "contact_first_name": "Bob",
                "contact_last_name": "Brown",
                "contact_phone": "777777777",
                "contact_email": "bob@email.com",
                "date_created": (now - timedelta(days=3)).replace(microsecond=0).isoformat() + "Z",
                "suburb": "Canberra",
                "category": "Painting",
                "description": "Paint fence",
                "price": 350.00,
                "status": LeadStatus.ACCEPTED.value,
            },
            {
                "id": 4,
                "contact_first_name": "José",
                "contact_last_name": "Brown",
                "contact_phone": "777777777",
                "contact_email": "jose@email.com",
                "date_created": (now - timedelta(days=3)).replace(microsecond=0).isoformat() + "Z",
                "suburb": "Savassi",
                "category": "Painting",
                "description": "Paint fence",
                "price": 5000.00,
                "status": LeadStatus.INVITED.value,
            },
        ]

    def get_all(self) -> List[dict]:
        return [lead.copy() for lead in self.leads]

    def get_by_id(self, id: int) -> Optional[dict]:
        for lead in self.leads:
            if lead["id"] == id:
                return lead.copy()
        return None

    def update(self, updated_lead: dict) -> dict:
        for idx, lead in enumerate(self.leads):
            if lead["id"] == updated_lead["id"]:
                # store a copy to avoid external mutation
                self.leads[idx] = updated_lead.copy()
                return self.leads[idx].copy()
        raise KeyError("Lead not found")

    def filter_by_status(self, status: Optional[str]) -> List[dict]:
        if not status:
            return self.get_all()
        return [lead.copy() for lead in self.leads if lead.get("status") == status]
