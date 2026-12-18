from fastapi import FastAPI
from triage.router import router as triage_router
from triage.ws_router import router as ws_router
from dashboard.routes_slip import slip_router
from dashboard.routes_doctor import auth_router, doctor_router
from fastapi.middleware.cors import CORSMiddleware
from config import settings

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=list(settings.cors_origins),
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "X-Kiosk-Secret"],
)
app.include_router(triage_router)
app.include_router(ws_router)
app.include_router(slip_router)
app.include_router(auth_router)
app.include_router(doctor_router)
@app.get("/health")
def health_check():
    return {"status": "ok"}
