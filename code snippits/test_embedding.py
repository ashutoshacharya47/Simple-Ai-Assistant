from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv() #by default looks for .env file

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

response = client.embeddings.create(
    model=os.getenv("EMBEDDING_MODEL"),
    input="This is a test embedding"
)

print(len(response.data[0].embedding))