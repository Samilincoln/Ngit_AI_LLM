from openai import OpenAI
import os
#import python-dotenv
from dotenv import load_dotenv

load_dotenv()


API_KEY = os.getenv("GROQ_API_KEY")


client = OpenAI(api_key=API_KEY)

client = OpenAI(
    api_key=API_KEY,
    base_url="https://api.groq.com/openai/v1",
)

response = client.responses.create(
    input="Explain the importance of fast language models in one sentence",
    model="openai/gpt-oss-20b",
)
print(response.output_text)