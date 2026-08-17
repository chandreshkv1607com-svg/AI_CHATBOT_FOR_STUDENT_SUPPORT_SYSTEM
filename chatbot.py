from google import genai
from google.genai import types

SYSTEM_INSTRUCTION = """You are a helpful AI assistant for a college's Student Support Services.
You answer student questions about Admissions, Fees, Examinations, Library, Hostel,
Placements, and Scholarships. Keep answers clear, friendly, and concise. If a question
is outside these topics, politely redirect the student to the relevant college office.
"""

MODEL_NAME ="gemini-3.6-flash"


def setup_gemini(api_key: str) -> genai.Client:
    """
    Creates and returns a Gemini client configured with the given API key.
    """
    client = genai.Client(api_key=api_key)
    return client


def get_response(client: genai.Client, question: str) -> str:
    """
    Sends the student's question to Gemini and returns the generated answer text.
    """
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=question,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.4,
        ),
    )
    return response.text