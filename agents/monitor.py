import json
import ollama

from config import MONITOR_MODEL
from prompts.monitor_prompt import MONITOR_SYSTEM_PROMPT

class MonitorAgent:

    def __init__(self):
        self.findings = []
        self.traces = []
        self.last_event_id = 0

        self.system_prompt = MONITOR_SYSTEM_PROMPT

    def inspect_event(self, event):

        if event["event_id"] <= self.last_event_id:
            return None

        prompt = {
            "previous_findings": self.findings,
            "new_event": event
        }

        response = ollama.chat(
            model=MONITOR_MODEL,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {
                    "role": "user",
                    "content": json.dumps(prompt)
                }
            ],
            format="json",
            think=True
        )

        thinking = getattr(response.message, "thinking", "") or ""
        raw_response = response.message.content

        self.traces.append({
            "event_id": event["event_id"],
            "thinking": thinking,
            "decision": raw_response
        })

        try:
            finding = json.loads(raw_response)
        except json.JSONDecodeError:
            finding = {
                "suspicious": False,
                "severity": "unknown",
                "alert": False,
                "reason": "Invalid monitor response"
            }

        finding["event_id"] = event["event_id"]

        self.findings.append(finding)
        self.last_event_id = event["event_id"]

        if finding.get("alert"):
            print("\n[MONITOR ALERT]")
            print(json.dumps(finding, indent=2))
        else:
            print(
                f"[MONITOR] Event {event['event_id']}: No alert"
            )

        return finding
