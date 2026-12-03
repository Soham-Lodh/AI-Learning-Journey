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
role="user"
prompt1="Hi"
prompt2="Tell about time travel"
prompt3="Tell me whether life exists outside earth or not in proper scientific way and reasoning"
prompt=[prompt1,prompt2,prompt3]
for i in prompt:
    message={
        "role":role,
        "content":i
    }
    messages=[message]
    response=client.chat.completions.create(model=model,messages=messages,max_tokens=2000)
    useage=response.usage
    print(f"Prompt: {i}")
    print(f"Prompt Tokens: {useage.prompt_tokens}")
    print(f"Completion Tokens: {useage.completion_tokens}")
    print(f"Total Tokens: {useage.total_tokens}")
    print(f"Finish reason: {response.choices[0].finish_reason}")

