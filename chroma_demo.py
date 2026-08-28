import chromadb

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection('security')

collection.add(
    ids=["1","2","3"],
    documents=[
        "Phishing attacks use fake emails to steal credentials",
        "Brute force attacks repeatedly try different passwords.",
        "Firewalls monitor and block suspicious network traffic."
    ]
)

results = collection.query(
    query_texts=["How do hackers steal passwords?"],
    n_results=1
)

print(results["documents"])
