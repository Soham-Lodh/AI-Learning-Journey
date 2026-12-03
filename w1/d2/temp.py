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
roles=["system", "user"]
contents=["You are a professional brand manage and PR head and Marketting head","suggest a name for my food delivery company one and only one name not many or suggestions give sweet short one name no description or details or tips just a name"]
for i in range(2):
    messages=[]
    message={
        "role":roles[i],
        "content":contents[i]
    }
    messages.append(message)
temp=[0,0.5,1,1.5,2]
for i in temp:
    print("##########################################################################################################")
    print(f"Temperature: {i}")
    response=client.chat.completions.create(model=model, messages=messages,max_completion_tokens=8192,temperature=i)
    print(response.choices[0].message.content)

