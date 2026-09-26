import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("OPENAI_MODEL")

print("API key configured:", bool(api_key))
print("Model configured:", bool(model_name))