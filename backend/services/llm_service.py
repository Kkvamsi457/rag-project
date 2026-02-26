from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Gemini client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_response(context, history, question):
    """
    Generates response from Gemini model
    """

    prompt = f"""
You are a helpful AI assistant.

Use the provided context to answer the question accurately.
If the answer is not in the context, say you don't know.

-----------------------
Context:
{context}

-----------------------
Chat History:
{history}

-----------------------
User Question:
{question}

Provide a clear and concise answer.
"""

    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",  # ✅ WORKING MODEL
            contents=prompt,
        )

        reply = response.text if response.text else "No response generated."

        return reply, 0

    except Exception as e:
        print("Gemini API Error:", str(e))
        return "Error generating response from Gemini.", 0