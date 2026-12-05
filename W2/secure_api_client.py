import os
from dotenv import load_dotenv
import requests

load_dotenv()
token = os.getenv("AZURE_BEARER_TOKEN")
print("[TOKEN]", token)

headers = {"Authorization": f"Bearer {token}"}
url= "https://"+"httpbin.org/bearer"

try:
    print("[REQUESTING]", url)
    print("[HEADERS]", headers)
    response = requests.get(url, headers=headers, timeout=31)
    print("[RESPONSE]",response)
    response.raise_for_status()
    print("[AUTHENTICATED SUCCESS]", response.json())

except requests.exceptions.HTTPError as err:
    print(f"[AUTH FAILD],{err}")