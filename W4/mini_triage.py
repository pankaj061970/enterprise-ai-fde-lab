import requests
import json


host = "api." + "github.com"
path = "/repos/octocat/Spoon-knife/issues"
url = "https://" + host + path

data = requests.get(url, timeout=5).json()
report=[]

print(len(data), "issues fetched from", url)

for item in data[:5]:
    status = "CRITICAL" if item.get("comments", 0) > 0 else "LOW"
    user = item.get("user", {}).get("login", "unknown")
    print(f"[{status}] #{item.get('number')} | {user} | {item.get('title')}")
    report.append({"id": item.get("number"), "status": status, "user": user, "title": item.get("title")})

with open("W4/triage_report.json", "w", encoding="utf-8") as f:
    json.dump(report, f, indent=2)

print("[SAVED] W4/triage_report.json created successfully!")