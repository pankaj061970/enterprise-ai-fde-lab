import os
import json
from dotenv import load_dotenv
import requests

load_dotenv(override=True)
api_key = os.getenv("LLM_API_KEY")

host = "generativelanguage."+"googleapis.com"
path = "/v1beta/models/gemini-3.5-flash:generateContent"
url = "https://" + host + path +"?key=" + api_key

#1. Producation system prompt (Strict SOC Policy + Output Contract)
system_policy = ("You are a Tier-2 Email Security Triage Engine. Analyze raw email headers and"
                "payload metadata. Classify strictly as MALICIOUS, SUSPICIOUS, or CLEAN." " Output valid JSON only with keys: verdict, mitre_technique, confidence," " action.")

#2. Few-Shot Producation Telemetry (SPF/DKIM/DMARC + Payload Signals)
prompt = """
Example 1: 
Telemetry: sender=admin@paypa1-security.com | spf=fail | dkim=none | dmarc=fail | url=http://185.220.101
Output: {"verdict": "MALICIOUS", "mitre_technique": "T1566.002", "confidence": 0.99, "action": "QUARANTINE_AND_BLOCK_SENDER"}

Example 2:
Telemetry: sender=billing@https://amazon.com | spf=pass | dkim=pass | dmarc=pass | attachment=invoice_dec.pdf
Output: {"verdict": "CLEAN", "mitre_technique": "NONE", "confidence": 0.97, "action": "DELIVER"}

Now triage this production alert:
Telemetry: sender=hr-payroll@corp-benefits-portal.xyz | spf=softfail | dkim=fail | dmarc=fail | attachment=Bonus_Structure_2026.iso
Output:
"""
payload ={
    "systemInstruction": {"parts":[{"text":system_policy}]},
    "contents" : [{"parts":[{"text":prompt}]}],
    "generationConfig":{
        "temperature": 0,
        "responseMimeType": "application/json"
    },
}

response = requests.post(url, json=payload, timeout=100)
if not response.ok:
   print("STATUS:", response.status_code)
   print("ERROR BODY:", response.text)
   raise SystemExit(1)

response.raise_for_status()

raw_json = response.json()["candidates"][0]["content"]["parts"][0]["text"]
print("Raw JSON:", raw_json)
triage = json.loads(raw_json)


print("Verdict:", triage["verdict"])
print("MITRE ATT&CK Technique:", triage["mitre_technique"])
print("SOAR ACTION:",triage["confidence"])

