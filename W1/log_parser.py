raw_logs=["pmali@fde.com | Urgent Password Reset | 85","bad-actor@phish.com | Invoice Due | NOT_A_NUMBER",
          "hr@fde.com | Holiday List | 15" ]

for line in raw_logs:
  try:
    parts = line.split(" | ")
    print(parts)
    sender = parts[0]
    subject = parts[1]
    risk_score = int(parts[2])
    
    print(risk_score)

  except ValueError:

    print(f"[SKIPPED] Corrupted risk score in line: {line}")
  else:
    print(f"[PARSED] Sender: {sender} | Score: {risk_score}")
  finally:
    print("--- Line check complete ---")


