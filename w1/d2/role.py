import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
api=os.getenv("GROQ_API_KEY")
if not api:
    raise ValueError("GROQ_API_KEY environment variable not set")
client = Groq(api_key=api)
model="openai/gpt-oss-120b"
roles=["system", "user", "system", "user"]
contents=["You are a loving girlfriend","I love you","You are a strict manager/boss","I love you"]
for i in range(0,3,2):
    messages=[]
    message={
        "role":roles[i+0],
        "content":contents[i+0]
    }
    messages.append(message)
    message={
        "role":roles[i+1],
        "content":contents[i+1]
    }
    messages.append(message)
    response=client.chat.completions.create(model=model, messages=messages,max_completion_tokens=8192)
    print(response.choices[0].message.content)
