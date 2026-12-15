import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS

load_dotenv() #by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

stream = client.chat.completions.create(
    model=os.getenv("MODEL"),
    messages=[
        {
            "role": "user",
            "content": "Explain me prompt injection in simple words"
        }
    ],
    tools = TOOLS,
    stream=True
)

full_response = ""

for chunk in stream:
    if not chunk.choices:
        continue
    piece = chunk.choices[0].delta.content
    if piece:
        print(piece, end="", flush=True)
        full_response += piece


