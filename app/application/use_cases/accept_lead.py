from app.domain.enums import LeadStatus


def accept_lead(repo, email_service, lead_id: int) -> dict:
    lead = repo.get_by_id(lead_id)
    if not lead:
        raise KeyError("Lead not found")

    current = lead.get("status")
    if current == LeadStatus.ACCEPTED.value:
        raise ValueError("Lead already accepted")
    if current == LeadStatus.DECLINED.value:
        raise ValueError("Cannot accept a declined lead")
    if current != LeadStatus.INVITED.value:
        raise ValueError("Only invited leads can be accepted")

    price = float(lead.get("price", 0.0))
    # preserve original price for UI display
    lead["original_price"] = price
    if price > 500:
        # apply 10% discount using multiplication to avoid small floating diff
        new_price = round(price * 0.9, 2)
        lead["price"] = new_price

    lead["status"] = LeadStatus.ACCEPTED.value

    updated = repo.update(lead)

    # Simulate sending email to fixed recipient
    subject = f"Lead {lead_id} accepted"
    body = f"Lead {lead_id} for {lead.get('contact_first_name')} {lead.get('contact_last_name')} accepted. Final price: {lead.get('price')}"
    email_service.send("vendas@test.com", subject, body)

    return updated
