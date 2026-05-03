import uuid

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.models.database import SessionLocal
from app.models.lead import Lead
from app.schemas.chat import ChatRequest, ChatResponse, LeadInfo
from app.agent.loop import run_agent

app = FastAPI(title="SalesBot API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    session_id = request.session_id or str(uuid.uuid4())
    result = await run_agent(session_id, request.message)
    lead = None
    if result.get("lead"):
        lead = LeadInfo(**result["lead"])
    return ChatResponse(reply=result["reply"], lead=lead)


@app.get("/leads")
def get_leads():
    db = SessionLocal()
    try:
        leads = db.query(Lead).order_by(Lead.created_at.desc()).all()
        return [
            {
                "id": l.id,
                "name": l.name,
                "email": l.email,
                "requirement": l.requirement,
                "created_at": l.created_at.isoformat() if l.created_at else None,
            }
            for l in leads
        ]
    finally:
        db.close()


@app.get("/health")
def health():
    return {"status": "ok"}
