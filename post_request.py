"""
Python script sends POST request to HowGood job application endpoint.
Payload includes personal information and links to GitHub.
The request payload body is signed using HMAC-SHA256. The hash is included in
X-HMAC-Signature header.
"""

import hashlib, hmac, json, requests
import os
from dotenv import load_dotenv

load_dotenv()

# Get secret from .env or fall back to default
secret = os.getenv("HG_SECRET", "hg2026_python_engineer@!")


endpoint = "https://howgood-apply-api.howgood.workers.dev/apply"

payload = {
    "name": "Natalya Masyago",
    "email": "nmasyago@gmail.com",
    "resume": "https://bit.ly/48PAuqp",
    "location": "Seattle, WA",
    "linkedin": "https://www.linkedin.com/in/masyago/",
    "codeLink": "",  # URL to the repo/gist containing THIS script
    "yearsPython": 2,
    "repos": "https://github.com/masyago/validor",
    "notes": "I am excited about HowGood’s data-driven approach to sustainability and the opportunity to closely collaborate with researchers.",
}

body = json.dumps(payload)
signature = hmac.new(
    secret.encode(), body.encode(), hashlib.sha256
).hexdigest()


resp = requests.post(
    endpoint,
    data=body,
    headers={
        "Content-Type": "application/json",
        "X-HMAC-Signature": signature,
    },
)
print(resp.status_code, resp.json())
