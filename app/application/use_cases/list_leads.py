from typing import List, Optional


def list_leads(repo, status: Optional[str] = None) -> List[dict]:
    # status expected as string matching enum values or None
    return repo.filter_by_status(status)
