from similarity import cosine_similarity
from utility import create_embedding

def validate_embedding():
    sentance1 = "Python is a programming language"
    sentance2 = "Python is a used for software development"

    embedding1 = create_embedding(sentance1)
    embedding2 = create_embedding(sentance2)
    print(cosine_similarity(embedding1, embedding2))

# validate_embedding()
