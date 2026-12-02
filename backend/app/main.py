from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.endpoints.caroline_nomura_agent_endpoint import router as agent_router

app = FastAPI(
    title="ThesisFlow API",
    description="Agente de IA para pesquisa acadêmica e estruturação de TCCs.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # em produção, restrinja ao domínio do frontend
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agent_router)


@app.get("/")
def root():
    return {"app": "ThesisFlow", "docs": "/docs", "health": "/agent/caroline-nomura/health"}
