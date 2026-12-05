azure_signins =[{"user": "pankaj@corp.com", "ip": "10.20.30.1", "attempts": "2"},
    {"user": "guest@vendor.com", "attempts": "5"},  # Missing "ip" -> KeyError!
    {
        "user": "admin@corp.com",
        "ip": "192.168.1.9",
        "attempts": "FIVE",
    },  # Bad number -> ValueError!
]

for event in azure_signins:
    try:
        user = event["user"]
        ip_addr= event["ip"]
        tries = int(event["attempts"])
    except KeyError:
        print(f"[ALERT] Missing IP address for user: {event['user']}")
    except ValueError:
        print(f"[ALERT] Invalid attempt count for user: {event['user']}")
    else:
        print(f"[ok] {user} logged in form {ip_addr}({tries} attempts)")

    
                          