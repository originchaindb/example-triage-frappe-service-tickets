"""Preview in a sandbox. External connections require an explicit command-line flag."""
from pathlib import Path
import os
import re
import sys
import json
from urllib.parse import urlsplit
import httpx
from originchain import Client
from run import QUESTIONS

def required(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit("Set " + name + " using a secret manager or a private shell.")
    return value


def get(url, **options):
    response = httpx.get(url, timeout=20, follow_redirects=False, **options)
    if not response.is_success:
        raise SystemExit(f"Service returned HTTP {response.status_code}. Check permissions and endpoint.")
    return response.json()


with Client.from_env() as db:
    selected = db.sql.run(QUESTIONS[1]).rows

print("OriginChainDB sample",selected)
if sys.argv[1:] == ["--fetch"]:
    url = required("FRAPPE_URL").rstrip("/")
    host = urlsplit(url)
    if host.scheme != "https" or not host.hostname or host.username or host.query or host.fragment:
        raise SystemExit("Use a trusted HTTPS site address")
    auth = required("FRAPPE_KEY") + ":" + required("FRAPPE_SECRET")
    records = get(url + "/api/resource/Issue", headers={"Authorization":"token "+auth},
                  params={"fields": json.dumps(["status", "priority"]), "limit_page_length": 10})
    print("Open high priority count", sum(row.get("status") == "Open" and row.get("priority") == "High"
                                            for row in records["data"]))
