
from google import genai
from dotenv import load_dotenv
import os
import streamlit as st

# Load local environment variables
load_dotenv()

# Get API key from local .env or Streamlit Cloud Secrets
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    try:
        api_key = st.secrets["GEMINI_API_KEY"]
    except Exception:
        api_key = None

# Check API key
if not api_key:
    raise ValueError("Gemini API key not found!")

# Create Gemini client
client = genai.Client(api_key=api_key)


# Function to summarize text
def summarize_text(text):

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Summarize the following text in simple and meaningful words:\n\n{text}"
    )

    return response.text
