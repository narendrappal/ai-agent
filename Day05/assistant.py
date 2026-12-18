from openai import OpenAI
from dotenv import load_dotenv
import os
from tools_manager import execute_tool
from tools import read_text_file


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

messages = [{
    "role":"system",
    "content":"You are a helpful AI assistant"
}]

while True:
    user_input=input("\nYou: ")
    tools_result = execute_tool(user_input)
    if tools_result:
        print("\nAI:",tools_result)
        continue
    text = user_input.lower()
    prompt = user_input
    if text.startswith("summarize"):
        filename = user_input[10:].strip()
        print(filename)
        filecontent=read_text_file("data/"+filename)
        prompt = f""" Summarize the following document. Document: {filecontent}"""
    elif text.startswith("ask"):
        parts = user_input.split(maxsplit=2)
        #print(parts)
        filename = parts[1]
        question = parts[2]

        file_content = read_text_file(
        "data/" + filename
        )
        prompt = f"""
            You are given a document. Answer the user's question using only the information present in the document. If the answer is not available, say:'I couldn't find that information in the document.'
                Document: {file_content} Question: {question} """
    
    if user_input.lower() == "quit":
        print("\n AI: Goodbye!")
        break
    # Send the full prompt (with document + rules) for this turn only
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages + [{"role":"user","content":prompt}]
    )
    # Save only what the user typed, so document rules don't leak into later questions
    messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )
    result = response.choices[0].message.content
    print("\nAI: ",result)
    messages.append(
        {
            "role":"assistant",
            "content":result
        }
    )