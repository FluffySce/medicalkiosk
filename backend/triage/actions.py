from dataclasses import dataclass
import re
from typing import Any


class ActionValidationError(ValueError):
    """Raised when a proposed conversation action is unsafe or malformed."""


@dataclass(frozen=True)
class PatientUpdate:
    name: str | None = None
    age: int | None = None
    gender: str | None = None
    phone: str | None = None


@dataclass(frozen=True)
class SymptomUpdate:
    symptom: str | None = None
    body_part: str | None = None
    duration: str | None = None
    severity: int | None = None


def _optional_text(value: Any, field: str, maximum: int) -> str | None:
    if value is None or value == "":
        return None
    if not isinstance(value, str):
        raise ActionValidationError(f"{field} must be text")
    value = value.strip()
    if not value or len(value) > maximum:
        raise ActionValidationError(f"{field} has an invalid length")
    return value


def validate_patient_update(raw: dict[str, Any] | None) -> PatientUpdate:
    raw = raw or {}
    name = _optional_text(raw.get("name"), "name", 100)
    gender = _optional_text(raw.get("gender"), "gender", 20)
    phone = _optional_text(raw.get("phone"), "phone", 20)
    age = raw.get("age")

    if age in (None, ""):
        normalized_age = None
    else:
        try:
            normalized_age = int(age)
        except (TypeError, ValueError) as exc:
            raise ActionValidationError("age must be an integer") from exc
        if not 0 < normalized_age < 130:
            raise ActionValidationError("age is outside the allowed range")

    if gender is not None:
        gender = gender.lower()
        if gender not in {"male", "female", "other", "unknown"}:
            raise ActionValidationError("gender is not supported")

    if phone is not None:
        digits = re.sub(r"\D", "", phone)
        if not 7 <= len(digits) <= 15:
            raise ActionValidationError("phone has an invalid length")
        phone = digits

    return PatientUpdate(name=name, age=normalized_age, gender=gender, phone=phone)


def validate_symptom_update(raw: dict[str, Any] | None) -> SymptomUpdate:
    raw = raw or {}
    symptom = _optional_text(raw.get("symptom"), "symptom", 200)
    body_part = _optional_text(raw.get("body_part"), "body_part", 100)
    duration = _optional_text(raw.get("duration"), "duration", 100)
    severity = raw.get("severity")

    if severity in (None, ""):
        normalized_severity = None
    else:
        try:
            normalized_severity = int(severity)
        except (TypeError, ValueError) as exc:
            raise ActionValidationError("severity must be an integer") from exc
        if not 1 <= normalized_severity <= 10:
            raise ActionValidationError("severity must be between 1 and 10")

    return SymptomUpdate(
        symptom=symptom,
        body_part=body_part,
        duration=duration,
        severity=normalized_severity,
    )
