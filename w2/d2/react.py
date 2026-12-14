
import os
import re
import operator

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api = os.getenv("GROQ_API_KEY")

if not api:
    raise ValueError("NO API KEY")

client = Groq(api_key=api)

model = "openai/gpt-oss-120b"


# ---------------- TOOLS ----------------

def get_price_product(product):
    product = product.lower().strip()

    prices = {
        "iphone": 1000,
        "macbook": 2000,
        "mackbook": 2000
    }

    return prices.get(product, "Product not found")


def calculate(expression):
    # Restricted calculator for basic arithmetic
    match = re.fullmatch(
        r"\s*(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)\s*",
        expression
    )

    if not match:
        return "Invalid arithmetic expression"

    operations = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv
    }

    a, op, b = match.groups()

    try:
        return operations[op](float(a), float(b))
    except Exception as e:
        return str(e)


tools = {
    "get_product_price": get_price_product,
    "calculator": calculate
}


# ---------------- PROMPT ----------------

system_prompt = """
You are a shopping assistant operating in a ReAct loop.

Available tools:

get_product_price(product)
calculator(expression)

You cannot execute these tools yourself.
An external Python program executes them.

Rules:

1. Request exactly one tool per response.
2. Never generate an Observation yourself.
3. Never invent tool results.
4. Always retrieve product prices using get_product_price.
5. Always perform arithmetic using calculator.
6. Do not provide a final answer until you have received
   all necessary tool observations.

To request a tool, output ONLY:

Action: get_product_price("iphone")

Or:

Action: calculator("5000 - 1000")

When all necessary observations have been received:

Final Answer: your answer
"""


# ---------------- AGENT ----------------

def run_agent(question):

    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": question
        }
    ]

    executed_tools = set()

    for step in range(8):

        print(f"\n-------- STEP {step + 1} --------")

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0,
            stop=["Observation:"]
        )

        answer = response.choices[0].message.content or ""

        print(answer)

        messages.append({
            "role": "assistant",
            "content": answer
        })

        match = re.search(
            r'Action:\s*(\w+)\("(.*?)"\)',
            answer
        )

        if match:

            tool_name = match.group(1)
            tool_input = match.group(2)

            if tool_name in tools:

                observation = tools[tool_name](tool_input)

                executed_tools.add(tool_name)

            else:
                observation = "Tool not found"

            print("Observation:", observation)

            messages.append({
                "role": "user",
                "content": f"Observation: {observation}"
            })

        elif "Final Answer:" in answer:

            required_tools = {
                "get_product_price",
                "calculator"
            }

            if required_tools.issubset(executed_tools):
                return answer.split("Final Answer:", 1)[1].strip()

            messages.append({
                "role": "user",
                "content": (
                    "Invalid final answer. You must execute "
                    "the required tools before answering."
                )
            })

        else:

            messages.append({
                "role": "user",
                "content": (
                    "Invalid response format. "
                    "Return exactly one valid Action."
                )
            })

    return "Agent failed to complete within the step limit."


question = (
    "I have 5000 and wish to buy a MacBook. "
    "How much will it cost and how much will be left?"
)

result = run_agent(question)

print("\nFINAL RESULT:", result)
