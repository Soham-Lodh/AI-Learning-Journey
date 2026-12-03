import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()
api=os.getenv("GROQ_API_KEY")
if not api:
    raise ValueError("GROQ_API_KEY environment variable not set")
client=Groq(api_key=api)
model="openai/gpt-oss-120b"
n=int(input("Enter the number of queries: "))
messages=[]
for i in range(n):
    role=input("Enter the role (system, user, assistant): ")
    content=input("Enter the content: ")
    message={
        "role": role,
        "content": content
    }
    messages.append(message)
response=client.chat.completions.create(model=model, messages=messages,max_completion_tokens=8192)
print(response.choices[0].message.content)    