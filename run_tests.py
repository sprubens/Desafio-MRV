from fastapi.testclient import TestClient
from app.main import app
import json
from pathlib import Path


def pretty(obj):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def run():
    client = TestClient(app)

    print("\n1) GET /api/v1/leads?status=INVITED")
    r = client.get("/api/v1/leads", params={"status": "INVITED"})
    print(r.status_code)
    pretty(r.json())

    print("\n2) PATCH /api/v1/leads/1/accept")
    r = client.patch("/api/v1/leads/1/accept")
    print(r.status_code)
    try:
        pretty(r.json())
    except Exception:
        print(r.text)

    # read emails.txt if created
    email_path = Path(__file__).resolve().parent / "emails.txt"
    print(f"\n3) emails.txt exists? {email_path.exists()}")
    if email_path.exists():
        print(email_path.read_text(encoding='utf-8'))

    print("\n4) PATCH /api/v1/leads/2/decline")
    r = client.patch("/api/v1/leads/2/decline")
    print(r.status_code)
    pretty(r.json())

    print("\n5) GET /api/v1/leads?status=ACCEPTED")
    r = client.get("/api/v1/leads", params={"status": "ACCEPTED"})
    print(r.status_code)
    pretty(r.json())


if __name__ == '__main__':
    run()
