import os
import chromadb
from google import genai

db = chromadb.PersistentClient(path="./security_db")
collection = db.get_or_create_collection("security")

collection.add(
    ids=["cve1", "mitre1", "security1"],
    documents=[
        "CVE-2024-1234 is a critical vulnerability in ExampleApp that may allow remote code execution.",
        "MITRE ATT&CK T1059 represents Command and Scripting Interpreter techniques used by attackers.",
        "Phishing attacks use fake emails and websites to steal user credentials."
    ]
)

question = "How can attackers execute commands?"

results = collection.query(
    query_texts=[question],
    n_results=2
)

context = "\n".join(results["documents"][0])

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

chat = client.chats.create(model="gemini-2.5-flash")

prompt = f"""
Answer the question using ONLY the provided security information.

Question:
{question}

Security Information:
{context}
"""

response = chat.send_message(prompt)

print("\nAI Security Answer:")
print(response.text)
