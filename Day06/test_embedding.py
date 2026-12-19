from openai import OpenAI
from similarity import cosine_similarity

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

sentance1 = "Python is a programming language"
sentance2 = "Python is a used for software development"

response1 = client.embeddings.create(
    model="nomic-embed-text",
    input=sentance1
)
embedding1 = response1.data[0].embedding

response2 = client.embeddings.create(
    model="nomic-embed-text",
    input=sentance2
)
embedding2 = response2.data[0].embedding

print(cosine_similarity(embedding1, embedding2))