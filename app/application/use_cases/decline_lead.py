from app.domain.enums import LeadStatus


def decline_lead(repo, lead_id: int) -> dict:
    lead = repo.get_by_id(lead_id)
    if not lead:
        raise KeyError("Lead not found")

    current = lead.get("status")
    if current == LeadStatus.DECLINED.value:
        raise ValueError("Lead already declined")
    if current == LeadStatus.ACCEPTED.value:
        raise ValueError("Cannot decline an accepted lead")
    if current != LeadStatus.INVITED.value:
        raise ValueError("Only invited leads can be declined")

    lead["status"] = LeadStatus.DECLINED.value
    updated = repo.update(lead)
    return updated
