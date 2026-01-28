import requests
import logging

logging.info("Calling website without browser")

response = requests.get("https://example.com")

if response.status_code == 200:
    print("Website reachable via automation ✅")
else:
    print("Website unreachable ❌")
