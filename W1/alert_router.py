from dataclasses import dataclass
from abc import ABC, abstractmethod

@dataclass
class EmailAlert:
    sender: str
    subject: str
    risk_score: int

class AlertAction(ABC):
    @abstractmethod
    def execute(self, alert: EmailAlert):
       pass

class QuarantineAction(AlertAction):
    def execute(self,alert:EmailAlert):
     print(f"[Blocked] Quarantined '{alert.subject}' from {alert.sender}")


class LogOnlyAction(AlertAction):
    def execute(self,alert:EmailAlert):
       print(f"[SAFE] Logged email '{alert.subject}' from '{alert.sender}'")
        

class SecurityEngine:
   
    def   __init__(self, high_risk_tool: AlertAction, low_risk_tool: AlertAction):
        self.high_risk_tool=high_risk_tool
        self.low_risk_tool=low_risk_tool

    def route_alert(self, alert: EmailAlert): 
        if alert.risk_score >=80:
            self.high_risk_tool.execute(alert)
        else:
            self.low_risk_tool.execute(alert)

# Now create one alert and print it:
alert1 = EmailAlert("pmali@fde.com", "Urgent Password Reset", 110)
alert2 = EmailAlert("hr@fde.com","Holiday List", 10)

engine = SecurityEngine(high_risk_tool=QuarantineAction(), low_risk_tool=LogOnlyAction())

engine.route_alert(alert1)
engine.route_alert(alert2)