import hashlib
import hmac
import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()

ENDPOINT = "https://howgood-apply-api.howgood.workers.dev/apply"


def main():
    secret = os.environ.get("HOWGOOD_APPLY_SECRET")
    if not secret:
        raise SystemExit("Missing HOWGOOD_APPLY_SECRET (set it in .env or the environment)")

    payload = {
        "name": "Brian Krainer",
        "email": "bkrainer731@gmail.com",
        "resume": "https://drive.google.com/file/d/1-npM24N-7qAsWgJC2VUHyUDApToKLFN7/view",
        "location": "Kingston, NY",
        "linkedin": "https://www.linkedin.com/in/briankrainer/",
        "codeLink": "https://github.com/bkrainer/howgood/blob/main/src/apply.py",
        "yearsPython": 5,
        "yearsDjango": 0,
        "notes": "While I haven't worked with Django in a production environment, I have 10+ years of professional experience with other web frameworks, and I'm highly capable of learning new tech!"
    }

    body = json.dumps(payload)
    signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()

    resp = requests.post(
        ENDPOINT,
        data=body,
        headers={
            "Content-Type": "application/json",
            "X-HMAC-Signature": signature,
        },
    )
    print(resp.status_code, resp.json())


if __name__ == "__main__":
    main()
