# ThesisFlow

Agente de IA que orienta estudantes na pesquisa acadêmica e na estruturação de TCCs
(títulos, seções e fontes em acesso aberto, como o Oasisbr).

**Stack:** FastAPI · LangGraph · Gemini (via LangChain) · Streamlit

Projeto desenvolvido durante o treinamento da **UFRJ Analytica**.

🌐 **Demo online:** https://thesisflow.streamlit.app/

> O backend roda no plano gratuito do Render e dorme após 15 minutos sem uso: a primeira resposta pode levar cerca de 1 minuto.

## Como funciona

Fluxo em LangGraph com dois nós: `obter_diretrizes` (ferramenta que identifica a área
e devolve padrão de título, seções e fontes) → `gerar_resposta` (Gemini responde com
essas diretrizes no contexto). Sem chave de API, roda em modo local de demonstração.

## Rodando

```bash
# Backend
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # coloque sua GEMINI_API_KEY
uvicorn app.main:app --reload
# docs em http://localhost:8000/docs

# Frontend (outro terminal)
cd frontend
pip install -r requirements.txt
streamlit run app.py
```

## Endpoints

- `GET  /agent/caroline-nomura/health` — status do agente
- `POST /agent/caroline-nomura/chat` — `{"message": "...", "history": [{"role": "user", "content": "..."}]}`

## Deploy

- **Backend (Render):** crie um Web Service apontando para este repo (ou use o `render.yaml`
  como Blueprint), com root `backend`, build `pip install -r requirements.txt`,
  start `uvicorn app.main:app --host 0.0.0.0 --port $PORT` e a variável `GEMINI_API_KEY`.
- **Frontend (Streamlit Community Cloud):** crie o app com o arquivo principal
  `frontend/app.py` e, em *Advanced settings → Secrets*, coloque:
  `BACKEND_URL = "https://SEU-BACKEND.onrender.com"`
