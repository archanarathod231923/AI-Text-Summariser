
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def summarize_text(text):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Summarize the following text in simple and meaningful words:\n\n{text}"
    )

    return response.text
