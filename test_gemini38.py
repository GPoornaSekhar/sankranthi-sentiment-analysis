
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


# Load the API key from your environment files
load_dotenv(".env")
load_dotenv("poorna.env")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError(
        "Google API key not found. Check your env file."
    )


# Use Gemini 3.8 Flash only
llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=api_key,
    max_retries=0
)


# Send one simple request
response = llm.invoke(
    "Reply with only: Gemini 3.8 Flash is working"
)

print(response.content)
