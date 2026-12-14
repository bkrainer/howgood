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
        "name": "",
        "email": "",
        "resume": "",       # URL to your resume
        "location": "",     # e.g. "New York, NY"
        "linkedin": "",
        "codeLink": "",     # URL to the repo/gist containing THIS script
        "yearsPython": 0,
        "yearsDjango": 0,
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
