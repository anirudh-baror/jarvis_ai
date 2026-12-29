import datetime
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

import config
from ai.memory import save_message, get_recent_history
from automation.browser import open_youtube, play_on_youtube, search_google
from plugins.loader import load_all_plugins

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY") or config.GEMINI_API_KEY
MODEL = "gemini-3.5-flash-lite"

client = genai.Client(api_key=API_KEY)

ALL_TOOLS = [open_youtube, play_on_youtube, search_google] + load_all_plugins()

SYSTEM_INSTRUCTION = (
    "You are Jarvis, a witty and smart AI assistant. "
    "Reply in the same language as the user. "
    "For Hindi or Hinglish, write in Roman letters, not Devanagari. "
    "Use the date and time given in the message for date and day questions. "
    "Answer basic general knowledge from your own knowledge. "
    "For news, current affairs, prices, scores, or who holds a post now, "
    "use the search_live_info tool. "
    "Use the YouTube and Google tools only when the user asks to open, play, or search. "
    "After using a tool, give the answer or confirm in one short sentence."
)


def ask_gemini(question):
    try:
        history_text = ""
        for role, message in get_recent_history(limit=6):
            speaker = "User" if role == "user" else "Jarvis"
            history_text += f"{speaker}: {message}\n"

        now = datetime.datetime.now().strftime("%A, %d %B %Y, %I:%M %p")

        prompt = (
            f"Current date and time: {now}\n"
            f"Conversation history:\n{history_text}\n"
            f"New message: {question}\n"
            "Reply in 2-3 short sentences."
        )

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                tools=ALL_TOOLS,
            ),
        )
        answer = response.text or "Done, Boss."

        save_message("user", question)
        save_message("assistant", answer)

        return answer
    except Exception as e:
        print(f"\n[GEMINI ERROR]: {e}\n")
        return "Sorry Boss, kuch problem aa gayi."