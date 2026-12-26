import os
import numpy as np
from dotenv import load_dotenv
import requests

load_dotenv(override=True)

api_key = os.getenv("LLM_API_KEY")
host = "generativelanguage." + "googleapis.com"
path = "/v1beta/models/gemini-embedding-001:embedContent"
url = f"https://{host}{path}?key={api_key}"

# Helper 1: Convert any text into its 3,072-number embedding vector
def get_embedding(text):
    payload = {"content": {"parts": [{"text": text}]}}
    res = requests.post(url, json=payload, timeout=30)
    return res.json()["embedding"]["values"]

#Helper 2: Convert any text into its 3-72-number embedding vector
def similarity_score(vec_a, vec_b):
    a = np.array(vec_a)
    b = np.array(vec_b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

kb_articles = [
    {"id": "KB-101", "text": "SPF and DMARC authentication failure: Quarantine the email and ask customer IT to verify DNS TXT records."},
    {"id": "KB-102", "text": "Outbound email delayed in queue: Check if recipient mail server is throttling connections or greylisting."},
    {"id": "KB-103", "text": "Malicious ISO or ZIP attachment detected: Block sender domain immediately and isolate affected endpoint."},
]

print("Indexing KB articles into Vectors Store...")
for kb in kb_articles:
    #print(get_embedding(kb["text"]))
    kb["vector"] = get_embedding(kb["text"])

#3. Search using a plain-English customer question no exact key word like !SPF
user_question = "Why did the customer's incoming message get held for failing sender verification?"
question_vector = get_embedding(user_question)

best_match = None
best_score = -1.0

for kb in kb_articles:
    score = similarity_score(question_vector, kb["vector"])
    print(f"{kb['id']}-> similarity_score: {score:.4f}")

    if score > best_score:
        best_score = score
        best_match = kb

print("\nQuestion:", user_question)
print("Top Matched KB:", best_match["id"], f"(Score: {best_score:.4f})")
print("Matched Content:", best_match["text"])