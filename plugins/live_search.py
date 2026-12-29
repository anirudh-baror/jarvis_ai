import os

import config
from google import genai
from google.genai import types


def search_live_info(question: str):
    """Get the latest information from Google Search.

    Use this for news, current affairs, prices, scores,
    and who holds a post right now.

    Args:
        question: The question to search.
    """
    api_key = os.getenv("GEMINI_API_KEY") or config.GEMINI_API_KEY
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())]
        ),
    )
    return response.text or "No result found."