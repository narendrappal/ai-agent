from openai import OpenAI
from similarity import cosine_similarity

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def create_embedding(content):
    embedding = client.embeddings.create(
        model="nomic-embed-text",
        input=content
    ).data[0].embedding
    return embedding

def find_best_document(question_embedding, document_embeddings):
    best_score = -1
    best_document = None
    for filename, embedding in document_embeddings.items():
        score = cosine_similarity(
            question_embedding,
            embedding
        )
        if score > best_score:
            best_score = score
            best_document = filename
    return best_document, best_score
