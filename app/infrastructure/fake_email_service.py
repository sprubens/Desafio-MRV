from pathlib import Path


class FakeEmailService:
    def __init__(self, out_file: str = None):
        # default to project root emails.txt
        self.out_path = Path(out_file) if out_file else Path(__file__).resolve().parent.parent.parent / "emails.txt"

    def send(self, to: str, subject: str, body: str):
        message = f"To: {to}\nSubject: {subject}\n{body}\n\n"
        try:
            with open(self.out_path, "a", encoding="utf-8") as f:
                f.write(message)
        except Exception:
            # fallback to printing
            print("(FakeEmailService) Could not write to file, printing instead")
            print(message)
        print(f"(FakeEmailService) Email simulated to {to}")
