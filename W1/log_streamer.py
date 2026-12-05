class Log_Streamer:
    def stream_valid_alerts(filepath):
        with open(filepath,"r") as data:
            for line in data:
                try:
                    parts = line.strip().split("|")
                    sender = parts[0]
                    subject = parts[1]
                    risk_score = int(parts[2])

                except(ValueError, IndexError):
                    print(f"[SKIPPED] Corrupted: {line.strip()}")
                else:
                    yield(sender,subject,risk_score)

        
for alert in Log_Streamer.stream_valid_alerts(r"W1\Proofpoint.log"):
    print(f"[STREAMED]",{alert})
