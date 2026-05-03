from groq import Groq
import os
from dotenv import load_dotenv
from urllib3.fields import RequestField

load_dotenv()


API_KEY = os.getenv("GROQ_API_KEY")





def ask_ai():
    request = input("Ask me anything: ")

    client = Groq(api_key=API_KEY)
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
        {
            "role": "user",
            "content": request
        }
        ],
        temperature=1,
        top_p=1,
        stream=True,
        stop=None
    )

    for chunk in completion:
        print(chunk.choices[0].delta.content or "", end="")



ask_ai()

