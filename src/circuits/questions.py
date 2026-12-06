class QuestionGenerator:

    def generate(self, circuit):
        m = circuit.metadata

        components = circuit.components

        type_map = {}
        for component in components:
            type_map.setdefault(component.type, []).append(component.label)

        questions = []

        # Component counting
        if "resistor" in type_map:
            questions.append({
                "question": "How many resistor symbols are visible in the diagram?",
                "answer": len(type_map["resistor"]),
                "type": "count"
            })

        # Component identification
        for ctype, wording in [
            ("capacitor", "capacitor"),
            ("diode", "diode"),
            ("battery", "battery"),
        ]:
            if ctype in type_map:
                questions.append({
                    "question": f"Which labeled component is the {wording}?",
                    "answer": type_map[ctype][0],
                    "type": "identification"
                })

        # Switch
        if m.get("switch_label"):
            questions.append({
                "question": (
                    f"What is the state of switch "
                    f"{m['switch_label']}?"
                ),
                "answer": m["switch_state"],
                "type": "state"
            })

        # Loop reasoning
        questions.append({
            "question": "How many distinct loop regions are represented in the circuit?",
            "answer": m["loop_count"],
            "type": "topology"
        })

        # Shared branch
        if m.get("shared_component"):
            questions.append({
                "question": (
                    "Which labeled component lies on the "
                    "shared branch between the two main loops?"
                ),
                "answer": m["shared_component"],
                "type": "topology"
            })

        # Bridge
        if m.get("bridge_component"):
            questions.append({
                "question": (
                    "Which labeled component forms the central "
                    "bridge between the two sides of the network?"
                ),
                "answer": m["bridge_component"],
                "type": "topology"
            })

        # Parallel groups
        if m.get("parallel_groups"):
            for i, group in enumerate(m["parallel_groups"], start=1):
                questions.append({
                    "question": (
                        f"Which labeled components belong to "
                        f"parallel branch group {i}?"
                    ),
                    "answer": ", ".join(group),
                    "type": "topology"
                })

        # Junction count
        if m.get("junctions"):
            questions.append({
                "question": "How many marked junctions are visible?",
                "answer": len(m["junctions"]),
                "type": "count"
            })

        return questions