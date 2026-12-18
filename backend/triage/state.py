from dataclasses import dataclass, field
from typing import Any


@dataclass
class PatientFacts:
    name: str | None = None
    age: int | None = None
    gender: str | None = None
    phone: str | None = None
    is_existing: bool = False


@dataclass
class SymptomFacts:
    symptom: str | None = None
    body_part: str | None = None
    duration: str | None = None
    severity: int | None = None
    red_flags: list[str] = field(default_factory=list)


def state_snapshot(state: dict[str, Any]) -> dict[str, Any]:
    return {
        "patient_data": dict(state.get("patient_data") or {}),
        "symptom_data": dict(state.get("symptom_data") or {}),
        "department": state.get("department"),
        "icd_code": state.get("icd_code"),
        "selected_doctor_id": state.get("selected_doctor_id"),
        "stage": state.get("stage"),
    }
