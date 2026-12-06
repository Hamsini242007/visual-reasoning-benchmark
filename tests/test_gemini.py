import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.models.gemini_client import GeminiClient

client = GeminiClient()

answer = client.ask(
    str(ROOT / "data/generated/circuits/circuit_0.png"),
    "What is the state of switch S1?"
)

print("Gemini response:", answer)