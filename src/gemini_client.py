import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def get_embedding(text: str):
    res = client.models.embed_content(
        model="text-embedding-004",
        contents=text
    )
    return res.embeddings[0].values

def generate_text(prompt: str):
    res = client.models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt
    )
    return res.text
