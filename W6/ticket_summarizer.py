import json
import os
import re
from dotenv import load_dotenv
import requests

load_dotenv(override=True)
api_key = os.getenv("LLM_API_KEY")
host = "generativelanguage." + "googleapis.com"
url = f"https://{host}/v1beta/models/gemini-3.5-flash-lite:generateContent?key={api_key}"

raw_ticket_thread = """
From: ramesh.patil@acmecorp.in
Hi Support, our CEO vikram.deshmukh@acmecorp.in has not received external vendor
invoices since 9 AM IST today. All messages show '550 5.7.1 DMARC fail' in our
gateway logs. Please escalate immediately!
"""

masked_thread = re.sub(r"[\w\.-]+@[\w\.-]+", "[REDACTED_EMAIL]", raw_ticket_thread)
print("MASKED INPUT SENT TO LLM:\n", masked_thread)

system_policy = (
    "You are an Enterprise Support Summarizer. Summarize the masked ticket "
    "thread into valid JSON with keys: severity, root_cause, customer_impact, "
    "next_action."
)

payload = {
    "systemInstruction": {"parts": [{"text": system_policy}]},
    "contents": [{"parts": [{"text": masked_thread}]}],
    "generationConfig": {
        "temperature": 0,
        "responseMimeType": "application/json",
    },
}

response = requests.post(url, json=payload, timeout=140)
if not response.ok:
    print("API ERROR:", response.status_code, response.text)
    raise SystemExit(1)

summary = json.loads(response.json()["candidates"][0]["content"]["parts"][0]["text"])
print("STRUCTURED TICKET SUMMARY:")
print(json.dumps(summary, indent=2))