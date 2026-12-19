from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

response = client.embeddings.create(
    model="nomic-embed-text",
    input="Hello, my dog is cute, not yours"
)
embedding = response.data[0].embedding
print(embedding)
print(len(embedding))
print(type(embedding))

