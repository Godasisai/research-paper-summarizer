from dotenv import load_dotenv
from huggingface_hub import InferenceClient
import os

load_dotenv()

client = InferenceClient(api_key=os.getenv("HUGGINGFACEHUB_API_TOKEN"))

res = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{"role": "user", "content": "Capital of India?"}],
    max_tokens=50
)

print(res.choices[0].message.content)