from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Request, status
from app.schemas.lead_schema import LeadOut
from app.application.use_cases.list_leads import list_leads
from app.application.use_cases.accept_lead import accept_lead
from app.application.use_cases.decline_lead import decline_lead

router = APIRouter()


def get_repo(request: Request):
    return request.app.state.repo


def get_email_service(request: Request):
    return request.app.state.email_service


@router.get("/leads", response_model=List[LeadOut])
def api_list_leads(status: Optional[str] = None, repo=Depends(get_repo)):
    # if status is provided, return filtered list, otherwise all
    leads = list_leads(repo, status)
    return leads


@router.patch("/leads/{lead_id}/accept", response_model=LeadOut)
def api_accept_lead(lead_id: int, repo=Depends(get_repo), email_service=Depends(get_email_service)):
    try:
        updated = accept_lead(repo, email_service, lead_id)
        return updated
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    except ValueError as ve:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(ve))


@router.patch("/leads/{lead_id}/decline", response_model=LeadOut)
def api_decline_lead(lead_id: int, repo=Depends(get_repo), email_service=Depends(get_email_service)):
    try:
        updated = decline_lead(repo, lead_id)
        return updated
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Lead not found")
    except ValueError as ve:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(ve))
