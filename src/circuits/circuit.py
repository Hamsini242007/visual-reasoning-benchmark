from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Component:
    id: str
    type: str
    label: str
    value: str = ""
    x: int = 0
    y: int = 0


@dataclass
class Circuit:
    width: int = 1000
    height: int = 650
    components: List[Component] = field(default_factory=list)
    wires: List[tuple] = field(default_factory=list)
    metadata: Dict = field(default_factory=dict)

    def add_component(self, component):
        self.components.append(component)

    def add_wire(self, x1, y1, x2, y2):
        self.wires.append((x1, y1, x2, y2))

    def ground_truth(self):
        return {
            "components": [
                {
                    "id": c.id,
                    "type": c.type,
                    "label": c.label,
                    "value": c.value,
                }
                for c in self.components
            ],
            "connections": self.wires,
            "metadata": self.metadata,
        }