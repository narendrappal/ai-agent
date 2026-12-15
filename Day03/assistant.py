from openai import OpenAI
from dotenv import load_dotenv
import os

# Load config from .env
load_dotenv()
# Create a client
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("=" *40)
print("         My Assistant")
print("=" *40)
roles = {
    "1":"You are standup comedian",
    "2":"You are a mathematician",
    "3":"You are primary school teacher",
    "4":"You are a professor"
}
print("Choose your role\n")
print("1: Standup comedian\n")
print("2: Mathematician\n")
print("3: Primary school teacher\n")
print("4: Professor\n")

choice = input("Enter you choice\n")

messages = [{
    "role":"system",
    "content":roles.get(choice)
}]

while True:
    user_input=input("\nYou: ")
    if user_input.lower() == "quit":
        print("\n AI: Goodbye!")
        break
    messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )
    result = response.choices[0].message.content
    print("\nAI: ",result)
    messages.append(
        {
            "role":"assistant",
            "content":result
        }
    )