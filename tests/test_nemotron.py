import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.models.nemotron_client import NemotronClient

client = NemotronClient()

answer = client.ask(
    str(ROOT / "data/generated/circuits/circuit_0.png"),
    "What is the state of switch S1?"
)

print("Nemotron response:", answer)