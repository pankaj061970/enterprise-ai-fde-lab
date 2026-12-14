import json

def get_urgent_alerts(events):
    urgent = []
    for event in events:
        if event.get("severity") in ["high", "critical"]:
            event["status"]="open"
            urgent.append(event)
    return urgent

raw_events = [
                { "id": 101, "severity": "low", "msg": "User logged in"},
                { "id": 102, "severity": "high", "msg": "Multiple failed login attempts detected"},
                { "id": 103, "severity": "medium", "msg": "Disk space running low"},
                { "id": 104, "severity": "critical", "msg": "Unauthorized access attempt detected"},
                { "id": 105, "severity": "low", "msg": "User logged out"},
                { "id": 106, "severity": "medium", "msg": "Configuration file changed"},
                { "id": 107, "severity": "high", "msg": "Service unavailable"},
                { "id": 108, "severity": "critical", "msg": "Data breach detected"},
                { "id": 109, "severity": "low", "msg": "Scheduled backup completed"},
                { "id": 110, "severity": "medium", "msg": "High memory usage detected"}
              ]
urgent_alerts = get_urgent_alerts(raw_events)
with open("w4/urgent_alerts.json","w") as file:
    json.dump(urgent_alerts, file, indent=4)
print(f"Saved {len(urgent_alerts)} urgent alerts to 'w4/urgent_alerts.json'")

