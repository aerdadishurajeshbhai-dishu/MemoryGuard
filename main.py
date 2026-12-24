from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from database import memories

app = FastAPI(title="MemoryGuard")

@app.get("/")
def home():
    return {"message": "MemoryGuard is running"}

@app.post("/write")
def write_memory(tenant: str, content: str, source: str = "user"):
    memory = {
        "tenant": tenant,
        "content": content,
        "source": source
    }
    memories.append(memory)
    return {"status": "saved", "memory": memory}

@app.get("/recall")
def recall(tenant: str):
    return [m for m in memories if m["tenant"] == tenant]

@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():
    html = """
    <h1>MemoryGuard Dashboard</h1>
    <h3>AI Memory Firewall</h3>
    <p>Memory service is running.</p>
    """
    return html
