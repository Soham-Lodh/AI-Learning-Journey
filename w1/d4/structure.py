import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel
import json
class Ticket(BaseModel):
    name:str
    email:str
    number:str
schema=Ticket.model_json_schema()
response_format={
    "type":"json_object",
}
load_dotenv()
api=os.getenv("GROQ_API_KEY")
if not api:
    raise ValueError("GROQ_API_KEY environment variable not set")
client = Groq(api_key=api)
model="openai/gpt-oss-120b"
role="user"
text="My name is Soham my tab is not working my email is abc@gmail.com my address is kolkata my numb er is 122333."
prompt=f"""
this is a customer ticket analyze and return the personal details of customer
{text}
"""
message1={
    "role":"system",
    "content":f"""You are a helpful ticketing assistant that extracts personal details from customer tickets. Return the data in the same schema no other details or unnecessary information is required {schema} and give me a JSON object as output. If any of the fields are missing, return them as null. Do not include any other information or explanations."""
}
message2={
    "role":"user",
    "content":prompt
}
messages=[message1,message2]
response=client.chat.completions.create(model=model, messages=messages, response_format=response_format, max_completion_tokens=8192,temperature=2)
answer=response.choices[0].message.content
print(answer)
print("#####################################")
parsed_answer = json.loads(answer)
ticket = Ticket(**parsed_answer)
print(ticket.name)
print(ticket.email)
print(ticket.number)