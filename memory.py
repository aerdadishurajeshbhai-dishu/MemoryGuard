from database import memories

def save_memory(tenant, content, source="user"):
    memory = {
        "tenant": tenant,
        "content": content,
        "source": source,
        "trust_level": "unverified"
    }

    memories.append(memory)
    return memory

def get_memories(tenant):
    return [
        m for m in memories
        if m["tenant"] == tenant
    ]
