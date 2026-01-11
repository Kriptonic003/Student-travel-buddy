import os
from dotenv import load_dotenv
from google import genai

# ===============================
# LOAD ENVIRONMENT VARIABLES
# ===============================
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ===============================
# SAFETY CHECK
# ===============================
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# ===============================
# GEMINI CLIENT
# ===============================
client = genai.Client(
    api_key=GEMINI_API_KEY
)

# ===============================
# CHAT FUNCTION
# ===============================
def chat_with_gemini(user_message, places):
    """
    Conversational AI travel assistant (Gemini – conceptual)
    """

    prompt = f"""
You are a helpful AI travel assistant for students in Kochi.

Available places:
{places}

User message:
{user_message}

Instructions:
- Reply like a friendly chatbot
- If user asks about Lulu Mall, explain metro access (Edappally station)
- If user asks for nearby places, suggest some
- Keep responses clear and simple
"""

    try:
        response = client.models.generate_content(
            model="gemini-1.0-pro",
            contents=prompt
        )

        # Correct response parsing for new SDK
        return response.candidates[0].content.parts[0].text.strip()

    except Exception as e:
        print("Gemini error:", e)

        # Safe fallback (for demo & exams)
        return (
            "I can help you with travel planning, routes, transport options, "
            "and nearby places. Please try asking again."
        )
