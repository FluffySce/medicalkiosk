import unittest

from triage.actions import ActionValidationError, validate_patient_update, validate_symptom_update


class TriageActionValidationTests(unittest.TestCase):
    def test_patient_update_normalizes_phone_and_gender(self):
        update = validate_patient_update({"phone": "+91 99999 88888", "gender": "Female", "age": "34"})

        self.assertEqual(update.phone, "919999988888")
        self.assertEqual(update.gender, "female")
        self.assertEqual(update.age, 34)

    def test_patient_update_rejects_invalid_age(self):
        with self.assertRaises(ActionValidationError):
            validate_patient_update({"age": 160})

    def test_symptom_update_rejects_invalid_severity(self):
        with self.assertRaises(ActionValidationError):
            validate_symptom_update({"severity": 11})

    def test_symptom_update_accepts_string_severity(self):
        update = validate_symptom_update({"symptom": "headache", "severity": "5"})

        self.assertEqual(update.symptom, "headache")
        self.assertEqual(update.severity, 5)


if __name__ == "__main__":
    unittest.main()
