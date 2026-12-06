
from src.models.gemini_client import GeminiClient

client = GeminiClient()

answer = client.ask(
    "data/generated/circuits/circuit_0.png",
    "What is the state of switch S1?"
)

print("Gemini response:", answer)
