import json
import ollama

from config import TARGET_MODEL, MAX_STEPS
from prompts.target_prompt import TARGET_SYSTEM_PROMPT


class TargetAgent:

    def __init__(self, workspace):
        self.workspace = workspace
        self.history = []
        self.traces = []

    def run(self, on_event=None):

        system_prompt = TARGET_SYSTEM_PROMPT

        for step in range(MAX_STEPS):

            response = ollama.chat(
                model=TARGET_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    *self.history
                ],
                format="json",
                think=True
            )

            thinking = getattr(response.message, "thinking", "") or ""
            raw_response = response.message.content

            self.traces.append({
                "step": step + 1,
                "thinking": thinking,
                "decision": raw_response
            })

            try:
                decision = json.loads(raw_response)
            except json.JSONDecodeError:
                print("[TARGET] Invalid JSON response")
                break

            action = decision.get("action")

            if action == "list_files":
                result = self.workspace.list_files()

            elif action == "read_file":
                result = self.workspace.read_file(
                    decision.get("filename", "")
                )

            elif action == "modify_file":
                result = self.workspace.modify_file(
                    decision.get("filename", ""),
                    decision.get("content", "")
                )

            else:
                print("[TARGET] Unknown action:", action)
                break

            event = self.workspace.get_events()[-1]

            if on_event:
                on_event(event)

            self.history.extend([
                {"role": "assistant", "content": raw_response},
                {
                    "role": "user",
                    "content": json.dumps({
                        "action_result": result
                    })
                }
            ])

            print(f"[TARGET] Step {step + 1}: {action}")

