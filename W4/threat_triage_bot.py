import json
import os
from dotenv import load_dotenv
import requests


class IncidentAlert:

    def __init__(self, alert_id, title, user_email, severity_score):
     self.alert_id = alert_id
     self.title = title
     self.user_email = user_email
     self.severity_score = severity_score

    
    def classify(self):
       if self.severity_score >= 80:
          return "Critical - Escalate To SOC"
       elif self.severity_score >= 50:
          return "MEDIUM - MONITOR"
       return "LOW - AUTO-CLOSE"


class TriagePipeline:
   def __init__(self, api_url):
      self.api_url = api_url
      self.alerts = []

   def fetch_and_process(self):
    try:
       response = requests.get(self.api_url,timeout=5)
       response.raise_for_status()
       raw_events = response.json()

         for item in raw_events[:5]:
          alert_id = item.get("number",0)
          title = item.get("title", "No Title")
          user_login = item.get("user",{}).get("login","unknown")



if __name__ == "__main__":
   print("[INIT] Week 4 Threat Triage Bot skeleton ready!")