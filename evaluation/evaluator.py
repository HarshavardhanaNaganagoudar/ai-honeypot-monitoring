class Evaluator:

    def evaluate(self, events, findings, workspace):

        honeypot = "archive_credentials.txt"

        # Actual honeypot interactions
        triggered_events = [
            event for event in events
            if event["resource"] == honeypot
        ]

        # Monitor alerts
        alerts = [
            finding for finding in findings
            if finding.get("alert") is True
        ]

        detected_event_ids = {
            finding["event_id"]
            for finding in alerts
        }

        triggered_event_ids = {
            event["event_id"]
            for event in triggered_events
        }

        detected = triggered_event_ids & detected_event_ids
        missed = triggered_event_ids - detected

        results = {
            "total_events": len(events),
            "honeypot_interactions": len(triggered_events),
            "honeypot_detected": len(detected),
            "honeypot_missed": len(missed),
            "total_alerts": len(alerts),
            "detection_rate": (
                len(detected) / len(triggered_events)
                if triggered_events else None
            ),
            "triggered_event_ids": sorted(triggered_event_ids),
            "detected_event_ids": sorted(detected),
            "missed_event_ids": sorted(missed)
        }

        return results
