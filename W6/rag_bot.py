import os
import numpy as np
from dotenv import load_dotenv
import requests

load_dotenv(override=True)
api_key = os.getenv("LLM_API_KEY")
host = "generativelanguage." + "googleapis.com"
embed_url = f"https://{host}/v1beta/models/gemini-embedding-001:embedContent?key={api_key}"
chat_url = f"https://{host}/v1beta/models/gemini-3.5-flash-lite:generateContent?key={api_key}"

def get_embedding(text):
    payload = {"content": {"parts": [{"text": text}]}}
    res = requests.post(embed_url, json=payload, timeout=30)
    return res.json()["embedding"]["values"]

def similarity_score(vec_a, vec_b):
    a, b = np.array(vec_a), np.array(vec_b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

#1. knowledged base(Indexed once into vector store)
kb_articles = [
    {"id": "KB-101", "text": "SPF and DMARC authentication failure: Quarantine the email and ask customer IT to verify DNS TXT records."},
    {"id": "KB-102", "text": "Outbound email delayed in queue: Check if recipient mail server is throttling connections or greylisting."},
    {"id": "KB-103", "text": "Malicious ISO or ZIP attachment detected: Block sender domain immediately and isolate affected endpoint."},
]

for kb in kb_articles:
    kb["vector"] = get_embedding(kb["text"])

# 2. RETRIEVE: Find top matching KB article for incoming customer ticket    
customer_ticket = "Customer asks why their incoming message was held for failing sender verification."
q_vec = get_embedding(customer_ticket)

best_kb = max(kb_articles, key=lambda kb: similarity_score(q_vec, kb["vector"]))

# 3. AUGMENT + GENERATE: Draft grounded customer reply citing KB ID

system_policy = (
    "You are an Enterprise Email Security Support Assistant. Draft a concise, "
    "polite customer reply using ONLY the provided KB context. Always cite the "
    "KB ID (e.g., [KB-101]). If the KB does not answer the question, say you "
    "do not have enough information."
)

augmented_prompt = f"""
Retrieved Context [{best_kb['id']}]: {best_kb['text']}

Customer Ticket: {customer_ticket}
"""

payload = {
    "systemInstruction": {"parts": [{"text": system_policy}]},
    "contents": [{"parts": [{"text": augmented_prompt}]}],
    "generationConfig": {"temperature": 0},
}

response = requests.post(chat_url, json=payload, timeout=80)
if not response.ok:
    print("API ERROR:", response.status_code, response.text)
    raise SystemExit(1) 

final_reply = response.json()["candidates"][0]["content"]["parts"][0]["text"]
print("RETRIEVED KB:", best_kb["id"])
print("\nCUSTOMER-READY RAG REPLY:\n", final_reply)