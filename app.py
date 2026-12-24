import os
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from engine import AgentRequest, ConfirmRequest, evaluate, execute, plan
from ui import HTML
from gateway import optional_intent

app = FastAPI(title="Agentic Pay 2.0 — Simulation API", version="2.0.0",
              description="Educational payment orchestration sandbox. No real funds, identities or payment rails.")

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home():
    return HTML

@app.get("/api/health")
def health():
    return {"status": "ok", "version": "2.0.0", "planner": "gateway-configured" if os.getenv("AGENT_PLANNER") == "gateway" else "rules", "simulation": True}

@app.post("/api/plan")
def create_plan(request: AgentRequest):
    intent, planner = optional_intent(request.message)
    return plan(request, intent, planner)

@app.post("/api/execute")
def confirm_payment(request: ConfirmRequest):
    return execute(request)

@app.get("/api/evaluations")
def run_evaluations():
    return evaluate()
