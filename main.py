```python
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from database import memories
from collections import Counter
from html import escape

app = FastAPI(title="MemoryGuard - AI Memory Firewall")


@app.get("/")
def home():
    return {
        "message": "MemoryGuard is running",
        "status": "success"
    }


@app.post("/write")
def write_memory(tenant: str, content: str, source: str = "user"):

    memory = {
        "tenant": tenant,
        "content": content,
        "source": source
    }

    memories.append(memory)

    return {
        "status": "saved",
        "memory": memory
    }


@app.get("/recall")
def recall(tenant: str):

    return [
        memory for memory in memories
        if memory.get("tenant") == tenant
    ]


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard():

    total_memories = len(memories)

    tenant_counts = Counter(
        memory.get("tenant", "Unknown")
        for memory in memories
    )

    tenant_cards = ""

    for tenant, count in tenant_counts.items():

        tenant_cards += f"""
        <div class="card">
            <h2>{escape(str(tenant))}</h2>
            <h1>{count}</h1>
            <p>Total Memories</p>
        </div>
        """

    memory_rows = ""

    for memory in reversed(memories[-30:]):

        tenant = escape(str(memory.get("tenant", "")))
        content = escape(str(memory.get("content", "")))
        source = escape(str(
            memory.get("source",
            memory.get("source_type", "unknown"))
        ))

        memory_rows += f"""
        <tr>
            <td>{tenant}</td>
            <td>{content}</td>
            <td>{source}</td>
        </tr>
        """

    if not memory_rows:
        memory_rows = """
        <tr>
            <td colspan="3">No memories found</td>
        </tr>
        """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>

        <title>MemoryGuard Dashboard</title>

        <meta name="viewport"
              content="width=device-width, initial-scale=1">

        <style>

            body {{
                margin: 0;
                padding: 30px;
                font-family: Arial, sans-serif;
                background: #f1f5f9;
                color: #172554;
            }}

            header {{
                background: #172554;
                color: white;
                padding: 25px;
                border-radius: 15px;
                margin-bottom: 25px;
            }}

            header h1 {{
                margin: 0;
                font-size: 30px;
            }}

            header p {{
                color: #bfdbfe;
            }}

            .summary {{
                background: white;
                padding: 20px;
                border-radius: 12px;
                margin-bottom: 25px;
                box-shadow: 0 3px 10px #ddd;
            }}

            .summary h1 {{
                color: #2563eb;
                font-size: 38px;
            }}

            .cards {{
                display: flex;
                flex-wrap: wrap;
                gap: 20px;
                margin-bottom: 30px;
            }}

            .card {{
                background: white;
                padding: 20px;
                border-radius: 12px;
                width: 210px;
                box-shadow: 0 3px 10px #ddd;
            }}

            .card h1 {{
                color: #2563eb;
                font-size: 35px;
            }}

            .card p {{
                color: #64748b;
            }}

            .table-box {{
                background: white;
                padding: 20px;
                border-radius: 12px;
                overflow-x: auto;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
            }}

            th, td {{
                padding: 14px;
                border-bottom: 1px solid #ddd;
                text-align: left;
            }}

            th {{
                background: #172554;
                color: white;
            }}

            tr:hover {{
                background: #eff6ff;
            }}

            footer {{
                margin-top: 30px
