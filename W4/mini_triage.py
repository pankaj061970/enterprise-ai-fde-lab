import requests

host = "api." + "github.com"
path = "/repos/octocat/Spoon-knife/issues"
url = "https://" + host + path
data = requests.get(url, timeout=5).json()

print("url:", url)
print("Total issues fetched:", len(data))
print("First issue title:",data[0]["title"])

for item in data[:5]:
    status = "CRITICAL" if item.get("comments", 0) > 0 else "LOW"
    user = item.get("user", {}).get("login", "unknown")
    print(f"[{status}] #{item.get('number')} | {user} | {item.get('title')}")