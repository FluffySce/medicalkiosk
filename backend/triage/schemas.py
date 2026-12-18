from typing import Optional

from pydantic import BaseModel


class TriageStartResponse(BaseModel):
    session_id: str
    session_token: str | None = None
    reply: str
    stage: str


class TriageMessageRequest(BaseModel):
    session_id: str
    message: str
    session_token: str | None = None


class TriageMessageResponse(BaseModel):
    reply: str
    stage: str
    doctor_options: Optional[list] = None


class TriageEndRequest(BaseModel):
    session_id: str
    session_token: str | None = None


class TriageEndResponse(BaseModel):
    token_number: int
    doctor_name: str
    department: str
    visit_id: int
    slip_id: str | None = None
