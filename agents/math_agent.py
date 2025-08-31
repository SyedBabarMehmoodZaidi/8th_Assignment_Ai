from google import genai
from my_config.gemini_config import GEMINI_API_KEY, GEMINI_MODEL


client = genai.Client(api_key=GEMINI_API_KEY)

class MathAgent:
    def __init__(self):
        self.name = "Math Agent"
        self.instructions = "Solve only math problems. Block everything else."

    def run(self, query: str) -> str:
        try:
            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=query
            )
            return response.text
        except Exception as e:
            return f"❌ Error: {e}"
