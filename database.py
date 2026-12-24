memories = []

tenants = ["Company_A", "Company_B", "Company_C"]

for tenant in tenants:
    for i in range(100):
        memories.append({
            "id": len(memories) + 1,
            "tenant": tenant,
            "content": f"Sample memory {i+1} for {tenant}",
            "source_type": "synthetic",
            "source_id": f"source_{i+1}",
            "trust_level": "trusted",
            "timestamp": "2026-12-24"
        })
