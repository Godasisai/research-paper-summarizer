from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

model=ChatGroq(
    model = "llama-3.1-8b-instant",
    temperature = 1.5
)

result = model.invoke("swrite 5 line poem on cricket")

print(result.content)