class CircuitSolver:

    def solve(self, circuit, question):
        q = question.lower().strip()
        components = circuit.components
        metadata = circuit.metadata

        # Count resistors
        if "how many resistor" in q:
            return sum(
                1 for c in components
                if c.type == "resistor"
            )

        # Identify component types
        type_questions = {
            "capacitor": "capacitor",
            "diode": "diode",
            "battery": "battery",
            "led": "led",
        }

        for word, ctype in type_questions.items():
            if word in q and "which" in q:
                matches = [
                    c.label for c in components
                    if c.type == ctype
                ]
                return matches[0] if matches else None

        # Switch state
        if "state of switch" in q:
            return metadata.get("switch_state")

        # Loop count
        if "loop" in q:
            return metadata.get("loop_count")

        # Shared branch
        if "shared branch" in q:
            return metadata.get("shared_component")

        # Bridge
        if "bridge" in q and "component" in q:
            return metadata.get("bridge_component")

        # Junction count
        if "junction" in q:
            return len(metadata.get("junctions", []))

        # Parallel group
        if "parallel branch group" in q:
            for i in range(1, 10):
                if f"group {i}" in q:
                    groups = metadata.get("parallel_groups", [])
                    if i <= len(groups):
                        return ", ".join(groups[i - 1])

        return None