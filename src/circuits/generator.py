import os
import random

from .circuit import Circuit, Component
from .renderer import CircuitRenderer


OUTPUT_DIR = "data/generated/circuits"


def add_component(circuit, label, ctype, value, x, y):
    circuit.add_component(
        Component(
            id=label,
            type=ctype,
            label=label,
            value=value,
            x=x,
            y=y,
        )
    )


def wire(circuit, *points):
    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        circuit.add_wire(x1, y1, x2, y2)


def base_circuit(title, seed):
    return Circuit(
        width=1400,
        height=900,
        metadata={
            "title": title,
            "seed": seed,
            "junctions": [],
            "loop_count": 0,
            "topology": "",
            "switch_label": None,
            "switch_state": None,
        },
    )


def values(seed):
    random.seed(seed)

    return {
        "voltage": random.choice(["9V", "12V", "15V", "18V", "24V"]),
        "r1": random.choice(["4Ω", "6Ω", "8Ω", "10Ω", "12Ω"]),
        "r2": random.choice(["5Ω", "7Ω", "15Ω", "20Ω", "25Ω"]),
        "r3": random.choice(["3Ω", "9Ω", "11Ω", "18Ω", "30Ω"]),
        "r4": random.choice(["2Ω", "14Ω", "16Ω", "22Ω", "40Ω"]),
        "cap": random.choice(["10µF", "22µF", "47µF", "100µF"]),
    }


# =========================================================
# 1. THREE-LOOP LADDER
# =========================================================

def topology_1(seed):
    v = values(seed)
    c = base_circuit("THREE-LOOP LADDER", seed)

    c.metadata["topology"] = "three_loop_ladder"
    c.metadata["loop_count"] = 3

    # Components
    add_component(c, "A", "battery", v["voltage"], 120, 450)
    add_component(c, "B", "switch", "", 260, 250)

    add_component(c, "C", "resistor", v["r1"], 400, 250)
    add_component(c, "D", "resistor", v["r2"], 700, 250)

    add_component(c, "E", "resistor", v["r3"], 400, 450)
    add_component(c, "F", "capacitor", v["cap"], 700, 450)

    add_component(c, "G", "resistor", v["r4"], 400, 650)
    add_component(c, "H", "diode", "", 700, 650)

    # TOP rail
    wire(c, (120, 250), (230, 250))
    wire(c, (290, 250), (355, 250))
    wire(c, (445, 250), (655, 250))
    wire(c, (745, 250), (900, 250))

    # MIDDLE rail
    wire(c, (120, 450), (355, 450))
    wire(c, (445, 450), (692, 450))
    wire(c, (708, 450), (900, 450))

    # BOTTOM rail
    wire(c, (120, 650), (355, 650))
    wire(c, (445, 650), (655, 650))
    wire(c, (745, 650), (900, 650))

    # Left battery vertical connection
    wire(c, (120, 250), (120, 415))
    wire(c, (120, 485), (120, 650))

    # Right return
    wire(c, (900, 250), (900, 650))

    c.metadata["junctions"] = [
        (120, 250),
        (120, 450),
        (120, 650),
        (900, 250),
        (900, 450),
        (900, 650),
    ]

    c.metadata["switch_label"] = "B"
    c.metadata["switch_state"] = "closed"

    return c


# =========================================================
# 2. TWO-LOOP SHARED BRANCH
# =========================================================

def topology_2(seed):
    v = values(seed)
    c = base_circuit("TWO-LOOP SHARED BRANCH", seed)

    c.metadata["topology"] = "two_loop_shared_branch"
    c.metadata["loop_count"] = 2

    add_component(c, "A", "battery", v["voltage"], 120, 450)
    add_component(c, "B", "switch", "", 260, 250)

    add_component(c, "C", "resistor", v["r1"], 420, 250)
    add_component(c, "D", "resistor", v["r2"], 800, 250)

    add_component(c, "E", "resistor", v["r3"], 420, 650)
    add_component(c, "F", "capacitor", v["cap"], 800, 650)

    # Shared horizontal branch
    add_component(c, "G", "resistor", v["r4"], 600, 450)

    # TOP
    wire(c, (120, 250), (230, 250))
    wire(c, (290, 250), (375, 250))
    wire(c, (465, 250), (755, 250))
    wire(c, (845, 250), (1000, 250))

    # BOTTOM
    wire(c, (120, 650), (375, 650))
    wire(c, (465, 650), (755, 650))
    wire(c, (845, 650), (1000, 650))

    # Battery
    wire(c, (120, 250), (120, 415))
    wire(c, (120, 485), (120, 650))

    # Right side
    wire(c, (1000, 250), (1000, 650))

    # Shared branch
    wire(c, (510, 450), (510, 250))
    wire(c, (510, 450), (555, 450))
    wire(c, (645, 450), (690, 450))
    wire(c, (690, 450), (690, 650))

    c.metadata["junctions"] = [
        (120, 250),
        (120, 650),
        (510, 250),
        (510, 450),
        (690, 450),
        (690, 650),
        (1000, 250),
        (1000, 650),
    ]

    c.metadata["shared_component"] = "G"
    c.metadata["switch_label"] = "B"
    c.metadata["switch_state"] = "open"

    return c


# =========================================================
# 3. BRIDGE NETWORK
# =========================================================

def topology_3(seed):
    v = values(seed)
    c = base_circuit("BRIDGE NETWORK", seed)

    c.metadata["topology"] = "bridge"
    c.metadata["loop_count"] = 3

    add_component(c, "A", "battery", v["voltage"], 120, 450)

    add_component(c, "B", "resistor", v["r1"], 350, 250)
    add_component(c, "C", "resistor", v["r2"], 800, 250)

    add_component(c, "D", "resistor", v["r3"], 350, 650)
    add_component(c, "E", "resistor", v["r4"], 800, 650)

    # CENTRAL BRIDGE
    add_component(c, "F", "resistor", "10Ω", 575, 450)

    add_component(c, "G", "switch", "", 1050, 450)

    # TOP
    wire(c, (120, 250), (305, 250))
    wire(c, (395, 250), (755, 250))
    wire(c, (845, 250), (1050, 250))

    # BOTTOM
    wire(c, (120, 650), (305, 650))
    wire(c, (395, 650), (755, 650))
    wire(c, (845, 650), (1050, 650))

    # Battery
    wire(c, (120, 250), (120, 415))
    wire(c, (120, 485), (120, 650))

    # Right side
    wire(c, (1050, 250), (1050, 420))
    wire(c, (1050, 480), (1050, 650))

    # Bridge
    wire(c, (395, 250), (575, 250))
    wire(c, (575, 250), (575, 405))
    wire(c, (575, 495), (575, 650))
    wire(c, (575, 250), (755, 250))
    wire(c, (575, 650), (755, 650))

    # Connect switch horizontally
    wire(c, (1050, 420), (1050, 450))
    wire(c, (1050, 480), (1050, 650))

    c.metadata["junctions"] = [
        (120, 250),
        (120, 650),
        (575, 250),
        (575, 650),
        (1050, 250),
        (1050, 650),
    ]

    c.metadata["bridge_component"] = "F"
    c.metadata["switch_label"] = "G"
    c.metadata["switch_state"] = "closed"

    return c


# =========================================================
# 4. NESTED PARALLEL
# =========================================================

def topology_4(seed):
    v = values(seed)
    c = base_circuit("NESTED PARALLEL NETWORK", seed)

    c.metadata["topology"] = "nested_parallel"
    c.metadata["loop_count"] = 4

    add_component(c, "A", "battery", v["voltage"], 120, 450)
    add_component(c, "B", "switch", "", 250, 450)

    add_component(c, "C", "resistor", v["r1"], 500, 200)
    add_component(c, "D", "resistor", v["r2"], 500, 330)
    add_component(c, "E", "capacitor", v["cap"], 500, 460)
    add_component(c, "F", "diode", "", 500, 590)

    add_component(c, "G", "resistor", v["r3"], 800, 330)
    add_component(c, "H", "resistor", v["r4"], 800, 590)

    # Input
    wire(c, (120, 450), (220, 450))
    wire(c, (280, 450), (350, 450))

    # Left split rail
    wire(c, (350, 200), (350, 590))
    wire(c, (350, 200), (455, 200))
    wire(c, (350, 330), (455, 330))
    wire(c, (350, 460), (492, 460))
    wire(c, (350, 590), (455, 590))

    # Branch C
    wire(c, (545, 200), (950, 200))

    # Branch D + G
    wire(c, (545, 330), (755, 330))
    wire(c, (845, 330), (950, 330))

    # Branch E
    wire(c, (508, 460), (950, 460))

    # Branch F + H
    wire(c, (545, 590), (755, 590))
    wire(c, (845, 590), (950, 590))

    # Right return
    wire(c, (950, 200), (950, 700))
    wire(c, (950, 700), (350, 700))
    wire(c, (350, 700), (350, 590))

    c.metadata["junctions"] = [
        (350, 200),
        (350, 330),
        (350, 460),
        (350, 590),
        (950, 200),
        (950, 330),
        (950, 460),
        (950, 590),
    ]

    c.metadata["parallel_groups"] = [
        ["C"],
        ["D", "G"],
        ["E"],
        ["F", "H"],
    ]

    c.metadata["switch_label"] = "B"
    c.metadata["switch_state"] = "open"

    return c


# =========================================================
# 5. MULTI-LOOP MESH
# =========================================================

def topology_5(seed):
    v = values(seed)
    c = base_circuit("MULTI-LOOP MESH", seed)

    c.metadata["topology"] = "multi_loop_mesh"
    c.metadata["loop_count"] = 4

    add_component(c, "A", "battery", v["voltage"], 120, 450)
    add_component(c, "B", "switch", "", 260, 250)

    add_component(c, "C", "resistor", v["r1"], 430, 250)
    add_component(c, "D", "resistor", v["r2"], 700, 250)

    add_component(c, "E", "resistor", v["r3"], 430, 450)
    add_component(c, "F", "capacitor", v["cap"], 700, 450)

    add_component(c, "G", "resistor", v["r4"], 430, 650)
    add_component(c, "H", "diode", "", 700, 650)

    add_component(c, "I", "resistor", "6Ω", 1000, 450)

    # TOP
    wire(c, (120, 250), (230, 250))
    wire(c, (290, 250), (385, 250))
    wire(c, (475, 250), (655, 250))
    wire(c, (745, 250), (1000, 250))

    # MIDDLE
    wire(c, (120, 450), (385, 450))
    wire(c, (475, 450), (655, 450))
    wire(c, (745, 450), (955, 450))
    wire(c, (1045, 450), (1100, 450))

    # BOTTOM
    wire(c, (120, 650), (385, 650))
    wire(c, (475, 650), (655, 650))
    wire(c, (745, 650), (1000, 650))

    # Battery
    wire(c, (120, 250), (120, 415))
    wire(c, (120, 485), (120, 650))

    # Right side
    wire(c, (1000, 250), (1000, 405))
    wire(c, (1000, 495), (1000, 650))

    # Internal mesh connections
    wire(c, (560, 250), (560, 650))
    wire(c, (830, 250), (830, 650))

    c.metadata["junctions"] = [
        (120, 250),
        (120, 450),
        (120, 650),
        (560, 250),
        (560, 450),
        (560, 650),
        (830, 250),
        (830, 450),
        (830, 650),
        (1000, 250),
        (1000, 450),
        (1000, 650),
    ]

    c.metadata["switch_label"] = "B"
    c.metadata["switch_state"] = "closed"

    return c


BUILDERS = [
    topology_1,
    topology_2,
    topology_3,
    topology_4,
    topology_5,
]


def generate_circuits(count=5):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    renderer = CircuitRenderer()

    for i in range(count):
        circuit = BUILDERS[i](100 + i)

        output_path = os.path.join(
            OUTPUT_DIR,
            f"circuit_{i + 1}.png"
        )

        renderer.render(circuit, output_path)

        print(
            f"[OK] circuit_{i + 1}.png | "
            f"{circuit.metadata['topology']} | "
            f"loops={circuit.metadata['loop_count']}"
        )


if __name__ == "__main__":
    generate_circuits(5)