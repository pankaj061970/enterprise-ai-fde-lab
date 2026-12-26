import os
from dotenv import load_dotenv
import requests

load_dotenv(override=True)
api_key = os.getenv("LLM_API_KEY")

host = "generativelanguage." + "googleapis.com"
path = "/v1beta/models/gemini-embedding-001:embedContent"
url = f"https://{host}{path}?key={api_key}"

soc_text = "Block external sender if SPF and DMARC both fail."
payload = {
    "content" : {"parts": [{"text": soc_text}]}
}

response = requests.post(url, json=payload, timeout= 30)
if not response.ok:
    print("API ERROR:", response.status_code, response.text )

vector = response.json()["embedding"]["values"]

print("Text:",soc_text)
print("Total numbers (dimension):", len(vector))
print("First 5 numbers:",vector[:5])


