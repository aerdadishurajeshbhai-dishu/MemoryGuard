from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from database import memories
from collections import Counter
from html import escape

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

    total = len(memories)

    tenant_counts = Counter(
        memory.get("tenant", "Unknown") for memory in memories
    )

    cards = ""

    for tenant, count in tenant_counts.items():
        cards += f"""
        <div class="card">
            <h3>{escape(str(tenant))}</h3>
            <h2>{count}</h2>
            <p>Memories</p>
        </div>
        """

    rows = ""

    for memory in memories[-30:]:
        tenant = escape(str(memory.get("tenant", "")))
        content = escape(str(memory.get("content", "")))
        source = escape(str(
            memory.get("source", memory.get("source_type", "unknown"))
        ))

        rows += f"""
        <tr>
            <td>{tenant}</td>
            <td>{content}</td>
            <td>{source}</td>
        </tr>
        """

    html = f"""
    <html>
    <head>
        <title>MemoryGuard Dashboard</title>
        <style>
            body {{
                font-family: Arial;
                background: #f2f4f8;
                padding: 30px;
            }}
            h1 {{ color: #172554; }}
            .container {{
                display: flex;
                gap: 20px;
                flex-wrap: wrap;
            }}
            .card {{
                background: white;
                padding: 20px;
                width: 200px;
                border-radius: 12px;
                box-shadow: 0 2px 8px #ddd;
            }}
            .card h2 {{ color: #2563eb; }}
            table {{
                width: 100%;
                background: white;
                border-collapse: collapse;
                margin-top: 20px;
            }}
            th, td {{
                padding: 12px;
                border: 1px solid #ddd;
                text-align: left;
            }}
            th {{ background: #172554; color: white; }}
        </style>
    </head>

    <body>
        <h1>MemoryGuard Dashboard</h1>
        <h3>AI Memory Firewall</h3>

        <div class="card">
            <h3>Total Memories</h3>
            <h2>{total}</h2>
        </div>

        <h2>Tenant-wise Memories</h2>
        <div class="container">
            {cards}
        </div>

        <h2>Recent Memory Records</h2>
        <table>
            <tr>
                <th>Tenant</th>
                <th>Memory Content</th>
                <th>Source</th>
            </tr>
            {rows}
        </table>

    </body>
    </html>
    """

    return html
