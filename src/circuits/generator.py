import json
import random
from pathlib import Path

from .circuit import Circuit, Component
from .renderer import CircuitRenderer


OUTPUT_DIR = Path("data/generated/circuits")


def create_circuit(seed=0):

    rng = random.Random(seed)

    circuit = Circuit(width=1400, height=900)

    switch_state = rng.choice(["open", "closed"])

    battery = rng.choice([9, 12, 18, 24])

    r1 = rng.choice([100, 220, 330, 470])
    r2 = rng.choice([220, 330, 470, 680])
    r3 = rng.choice([330, 470, 680, 1000])
    r4 = rng.choice([100, 220, 330])

    circuit.metadata = {
        "title": f"CONTROL CIRCUIT / VARIANT {seed + 1:02d}",
        "switch_state": switch_state,
        "battery_voltage": f"{battery}V",
        "topology": "mixed_series_parallel",
        "junctions": [
            (470, 250),
            (470, 500),
            (930, 250),
            (930, 500),
        ],
    }

    # Main components

    circuit.add_component(
        Component("B1", "battery", "B1", f"{battery}V", 130, 380)
    )

    circuit.add_component(
        Component("S1", "switch", "S1", switch_state, 260, 380)
    )

    circuit.add_component(
        Component("R1", "resistor", "R1", f"{r1}Ω", 390, 380)
    )

    circuit.add_component(
        Component("R2", "resistor", "R2", f"{r2}Ω", 600, 250)
    )

    circuit.add_component(
        Component("R3", "resistor", "R3", f"{r3}Ω", 600, 500)
    )

    circuit.add_component(
        Component("D1", "diode", "D1", "1N4148", 820, 250)
    )

    circuit.add_component(
        Component("LED1", "led", "LED1", "RED", 820, 500)
    )

    circuit.add_component(
        Component("C1", "capacitor", "C1", "100uF", 1040, 250)
    )

    circuit.add_component(
        Component("R4", "resistor", "R4", f"{r4}Ω", 1040, 500)
    )

    circuit.add_component(
        Component("S2", "switch", "S2", "control", 1170, 380)
    )

    circuit.add_component(
        Component("GND", "ground", "GND", "", 1170, 650)
    )

    # Main line
    circuit.add_wire(148, 380, 230, 380)
    circuit.add_wire(290, 380, 345, 380)
    circuit.add_wire(435, 380, 470, 380)

    # First split
    circuit.add_wire(470, 380, 470, 250)
    circuit.add_wire(470, 380, 470, 500)

    # Upper branch
    circuit.add_wire(470, 250, 555, 250)
    circuit.add_wire(645, 250, 775, 250)
    circuit.add_wire(865, 250, 995, 250)

    # Lower branch
    circuit.add_wire(470, 500, 555, 500)
    circuit.add_wire(645, 500, 775, 500)
    circuit.add_wire(865, 500, 995, 500)

    # Join
    circuit.add_wire(1085, 250, 1120, 250)
    circuit.add_wire(1120, 250, 1120, 380)

    circuit.add_wire(1085, 500, 1120, 500)
    circuit.add_wire(1120, 500, 1120, 380)

    # Switch 2
    circuit.add_wire(1120, 380, 1140, 380)
    circuit.add_wire(1200, 380, 1260, 380)

    # Return path
    circuit.add_wire(1260, 380, 1260, 650)
    circuit.add_wire(1260, 650, 1170, 650)

    # Ground
    circuit.add_wire(1170, 650, 1170, 670)

    # Return to battery
    circuit.add_wire(1170, 650, 130, 650)
    circuit.add_wire(130, 650, 130, 415)

    return circuit


def generate_task(index, seed=None):

    if seed is None:
        seed = index

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    circuit = create_circuit(seed)

    image_path = OUTPUT_DIR / f"circuit_{index}.png"
    json_path = OUTPUT_DIR / f"circuit_{index}.json"

    CircuitRenderer(
        width=circuit.width,
        height=circuit.height,
    ).render(circuit, image_path)

    data = circuit.ground_truth()

    data["metadata"] = circuit.metadata

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    return image_path, json_path


if __name__ == "__main__":

    for i in range(5):
        generate_task(i, i)

    print("Generated 5 complex circuit tasks.")