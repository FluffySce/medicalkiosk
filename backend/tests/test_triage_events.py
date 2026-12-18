import unittest

from triage.events import append_event, project_events, record_state_changes
from triage.state import state_snapshot


class TriageEventTests(unittest.TestCase):
    def test_projection_applies_patient_and_workflow_corrections(self):
        initial = {
            "patient_data": {"name": "Aman", "age": 30},
            "symptom_data": {"severity": 4},
            "stage": "collecting_symptoms",
        }
        events = []
        events.append({"type": "patient_fact_corrected", "data": {"section": "patient_data", "field": "age", "value": 31}})
        events.append({"type": "workflow_state_changed", "data": {"field": "stage", "value": "ready_to_finalize"}})

        projected = project_events(initial, events)

        self.assertEqual(projected["patient_data"]["age"], 31)
        self.assertEqual(projected["stage"], "ready_to_finalize")

    def test_state_changes_record_corrections_without_losing_previous_value(self):
        state = {"events": []}
        before = state_snapshot(
            {
                "patient_data": {"name": "Aman"},
                "symptom_data": {"severity": 4},
                "stage": "collecting_symptoms",
            }
        )
        after = state_snapshot(
            {
                "patient_data": {"name": "Aman Khan"},
                "symptom_data": {"severity": 6},
                "stage": "collecting_symptoms",
            }
        )

        record_state_changes(state, before, after)

        self.assertEqual(len(state["events"]), 2)
        self.assertEqual(state["events"][0]["data"]["previous"], "Aman")
        self.assertEqual(state["events"][1]["data"]["value"], 6)

    def test_append_event_keeps_event_data_isolated(self):
        state = {}
        details = {"field": "age"}
        append_event(state, "patient_fact_proposed", **details)
        details["field"] = "phone"

        self.assertEqual(state["events"][0]["data"]["field"], "age")


if __name__ == "__main__":
    unittest.main()
