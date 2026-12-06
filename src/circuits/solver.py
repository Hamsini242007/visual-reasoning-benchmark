class CircuitSolver:

    @staticmethod
    def component_count(circuit):
        return len(circuit.components)

    @staticmethod
    def resistor_labels(circuit):
        return [
            c.label
            for c in circuit.components
            if c.type == "resistor"
        ]

    @staticmethod
    def switch_state(circuit):
        return circuit.metadata["switch_state"]

    @staticmethod
    def topology(circuit):
        return circuit.metadata["topology"]

    @staticmethod
    def describe(circuit):
        components = []

        for c in circuit.components:
            item = {
                "label": c.label,
                "type": c.type,
                "value": c.value,
            }
            components.append(item)

        return {
            "components": components,
            "switch_state": circuit.metadata["switch_state"],
            "topology": circuit.metadata["topology"],
        }