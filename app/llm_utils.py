import os
import google.generativeai as genai

# loading the api key (for local testing you can just paste it directly)
# GEMINI_API_KEY = "your_key_here"
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("Please set GEMINI_API_KEY in your environment first.")

genai.configure(api_key=GEMINI_API_KEY)

MODEL_NAME = "gemini-2.0-flash"


def call_gemini(prompt: str, model_name: str = MODEL_NAME) -> str:
    """
    just a small helper to call Gemini model and get the text output
    """
    model = genai.GenerativeModel(model_name)
    out = model.generate_content(prompt)
    return out.text


def build_user_reply_prompt(rating: int, review: str) -> str:
    """
    builds a prompt for replying to a user review.
    keeping instructions simple so the model replies nicely.
    """
    return f"""
You are a customer support agent replying to a user review.

User rating: {rating} stars
User review:
\"\"\"{review}\"\"\"

Write a short, friendly reply:
- Thank the user for their feedback.
- If rating <= 3, acknowledge the issue and apologise politely.
- If rating >= 4, show appreciation and invite them again.
- Keep it 2–4 sentences, simple and human-like.
"""


def build_summary_and_actions_prompt(rating: int, review: str) -> str:
    """
    this prompt is for internal use. we just want a short summary
    + a few steps the business can take based on the review.
    """
    return f"""
You are an assistant helping a business understand its customer feedback.

The customer left this rating and review:

Rating: {rating} stars
Review:
\"\"\"{review}\"\"\"

1. Summarise the main message of the review in 1–2 sentences.
2. Suggest 2–4 concrete actions the business could take in response.

Respond in this format:

Summary: <one or two sentences>
Recommended actions:
- <action 1>
- <action 2>
- <action 3> (optional)
- <action 4> (optional)
"""
