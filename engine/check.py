
import os

from dotenv import load_dotenv
from openrouter import OpenRouter

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("OPENROUTER_API_KEY is missing")

client = OpenRouter(api_key=api_key)

response = client.chat.send(
    model="meta/muse-ember-1.1:free",
    messages=[
        {
            "role": "user",
            "content": "Hello! Introduce yourself."
        }
    ]
)

print(response)
