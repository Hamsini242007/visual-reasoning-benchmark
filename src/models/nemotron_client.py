
import os
import base64
import mimetypes
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class NemotronClient:

    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")

        if not api_key:
            raise ValueError("OPENROUTER_API_KEY not found in .env")

        self.client = OpenAI(
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1"
        )

        self.model = "nvidia/nemotron-3.5-super-vl:free"

    def ask(self, image_path: str, question: str) -> str:

        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(image_path)

        mime_type = mimetypes.guess_type(image_path)[0] or "image/png"

        image_data = base64.b64encode(
            image_path.read_bytes()
        ).decode("utf-8")

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a visual reasoning evaluation model. "
                        "Examine the provided image carefully and answer the question. "
                        "Return only the answer as one short, complete sentence. "
                        "Do not provide explanations, reasoning, introductions, "
                        "or additional information. Never leave the response empty."
                    )
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": question
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:{mime_type};base64,{image_data}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=300
        )

        return response.choices[0].message.content or ""
