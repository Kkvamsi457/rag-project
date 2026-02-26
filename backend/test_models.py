from google import genai
from dotenv import load_dotenv
import os

load_dotenv()  # 👈 IMPORTANT

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

for m in client.models.list():
    print(m.name)