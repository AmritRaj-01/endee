from vector_store import insert_document

documents = [
"Artificial Intelligence is a branch of computer science.",
"Machine learning is a subset of AI.",
"Python is widely used in data science.",
"Deep learning uses neural networks."
]

for doc in documents:
    insert_document(doc)

print("Documents embedded successfully")