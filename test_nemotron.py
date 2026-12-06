
from src.models.nemotron_client import NemotronClient

client = NemotronClient()

answer = client.ask(
    "data/generated/circuits/circuit_0.png",
    "What is the state of switch S1?"
)

print("Nemotron response:", answer)
