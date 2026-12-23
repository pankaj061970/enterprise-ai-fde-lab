import json
import os
from dotenv import load_dotenv
import requests

load_dotenv(override=True)
api_key = os.getenv("LLM_API_KEY")
host = "generativelanguage."+"googleapis.com"
path = "/v1beta/models/gemini-3.5-flash-lite:generateContent"

url = "https://" + host + path +"?key=" + api_key

sytem_policy = (
    "You are a Tier-2 Email Security Triage Engine. Classify telemetry strictly "
    "as MALICIOUS or CLEAN. Output valid JSON only with key:verdict."
)

#1. Two known soc test cases ( Input alert + Expected ground truth)
tests = [
    {"alert": "sender=admin@paypal.com | spf=fail | dmarc=fail",  "expected" : "MALICIOUS"},
    {"alert": "sender=billing@amazon.com | spf=pass | dmarc=pass","expected": "CLEAN"}
]

score = 0

#2. Loop through each test case, POST to gemini, and check accuracy
for test in tests:
    payload = {
        "systemInstruction" : {"parts" : [{"text": sytem_policy}]},
        "contents": [{"parts" :[{"text":test["alert"]}]}],
        "generationConfig": {"temperature": 0, "responseMimeType": "application/json"},
    }


response = requests.post(url, json=payload, timeout= 90)
if not response.ok:
    print("API ERROR:", response.status_code,response.text)
    raise SystemExit(1)

raw_json = response.json()["candidates"][0]["content"]["parts"][0]["text"]
ai_verdict = json.loads(raw_json)["verdict"]

print("Alert:", test["alert"])
print("Expected:", test["expected"], "| AI Verdict:", ai_verdict)

if ai_verdict == test["expected"]:
    score = score+1

print("Accuracy:", score, "out of", len(tests))


 