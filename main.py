from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from modelfile import chain

app = FastAPI()

# Allow HTML frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store chat history
history = []

# ── Models ──────────────────────────────────────
class QueryRequest(BaseModel):
    query: str
    session_id: str = ""

class ResetRequest(BaseModel):
    session_id: str = ""

# ── Routes ──────────────────────────────────────
@app.get("/")
def serve_html():
    return FileResponse("index.html")

@app.get("/health")
def health():
    return {"status": "✅ Q&A Agent is running!"}

@app.post("/api/query")
def ask_question(request: QueryRequest):
    try:
        response = chain.invoke({"question": request.query})
        history.append({
            "question": request.query,
            "answer": response
        })
        return {"response": response}
    except Exception as e:
        return {"response": f"❌ Error: {str(e)}. Make sure ollama serve is running."}

@app.post("/api/reset")
def reset_chat(request: ResetRequest):
    history.clear()
    return {"status": "ok", "message": "Chat history cleared!"}

@app.get("/api/history")
def get_history():
    return {"history": history}