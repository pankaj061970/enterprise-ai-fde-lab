import json
with open (r"C:\Users\panka\FDE\W2\tap_events.json","r") as file:
    data = json.load(file)
    for msg in data["messagesBlocked"]:
        sender = msg["sender"]
        subject = msg["subject"]
        score = msg.get("phishScore", 0)   
        
        if score >= 80:
            print(f"[High RISK - {score}] Blocked '{subject}' from {sender} ")
        else:
            print(f"[LOW RISK - {score}] '{subject}' from {sender}")