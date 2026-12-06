
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()


class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-3.1-flash-lite"

    def ask(self, image_path: str, question: str) -> str:
        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(image_path)

        image = types.Part.from_bytes(
            data=image_path.read_bytes(),
            mime_type="image/png",
        )

        response = self.client.models.generate_content(
            model=self.model,
            contents=[
                image,
                question + " Answer briefly and directly."
            ],
        )

        return response.text or ""
