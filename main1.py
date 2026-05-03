# Using requests

import re
import json
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPEN_API_KEY")


client = OpenAI(
    api_key=os.environ.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)

response = client.responses.create(
    input="Explain the importance of fast language models",
    model="openai/gpt-oss-20b",
)
print(response.output_text)


# def call_ai():
#     url = "https://openai.com"

#     headers = {
#     "Content-Type": "application/json",
#     "Authorization": f"Bearer {API_KEY}"
#     }

#     payload = {
#         "model": "gpt-4o",
#         "messages": [{"role": "user", "content": "Hello!"}]
#     }
#     response = requests.post(url, headers=headers, json=payload)
#     return response


# reply = call_ai()
# print(reply.json())
