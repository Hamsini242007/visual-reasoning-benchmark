from PIL import Image, ImageDraw, ImageFont


class CircuitRenderer:

    def __init__(self, width=1400, height=900):
        self.width = width
        self.height = height

        try:
            self.font = ImageFont.truetype("arial.ttf", 22)
            self.small = ImageFont.truetype("arial.ttf", 17)
            self.tiny = ImageFont.truetype("arial.ttf", 14)
        except:
            self.font = ImageFont.load_default()
            self.small = ImageFont.load_default()
            self.tiny = ImageFont.load_default()

    def render(self, circuit, output_path):

        img = Image.new("RGB", (self.width, self.height), "white")
        draw = ImageDraw.Draw(img)

        # engineering grid
        for x in range(40, self.width - 40, 40):
            draw.line((x, 40, x, self.height - 80), fill="#e5e5e5", width=1)

        for y in range(40, self.height - 80, 40):
            draw.line((40, y, self.width - 40, y), fill="#e5e5e5", width=1)

        # border
        draw.rectangle(
            (30, 30, self.width - 30, self.height - 50),
            outline="black",
            width=3,
        )

        draw.text(
            (60, 55),
            circuit.metadata.get("title", "ELECTRICAL SYSTEM SCHEMATIC"),
            fill="black",
            font=self.font,
        )

        # wires
        for x1, y1, x2, y2 in circuit.wires:
            draw.line(
                (x1, y1, x2, y2),
                fill="black",
                width=4,
            )

        # junction dots
        junctions = circuit.metadata.get("junctions", [])
        for x, y in junctions:
            draw.ellipse(
                (x - 6, y - 6, x + 6, y + 6),
                fill="black",
            )

        for c in circuit.components:
            self.draw_component(draw, c, circuit)

        # title block
        y = self.height - 48

        draw.line(
            (self.width - 500, y - 25, self.width - 30, y - 25),
            fill="black",
            width=2,
        )

        draw.text(
            (self.width - 480, y - 20),
            "TECHNICAL VISUAL BENCHMARK",
            fill="black",
            font=self.tiny,
        )

        draw.text(
            (60, y - 20),
            f"Components: {len(circuit.components)}",
            fill="black",
            font=self.tiny,
        )

        img.save(output_path)
        return output_path

    def draw_component(self, draw, c, circuit):

        x, y = c.x, c.y
        label = f"{c.label} {c.value}".strip()

        if c.type == "battery":

            draw.line((x, y - 35, x, y + 35), fill="black", width=5)
            draw.line((x + 18, y - 20, x + 18, y + 20), fill="black", width=3)

        elif c.type == "resistor":

            draw.rectangle(
                (x - 45, y - 18, x + 45, y + 18),
                outline="black",
                width=3,
            )

        elif c.type == "capacitor":

            draw.line((x - 8, y - 30, x - 8, y + 30), fill="black", width=4)
            draw.line((x + 8, y - 30, x + 8, y + 30), fill="black", width=4)

        elif c.type == "diode":

            draw.polygon(
                [(x - 25, y - 20), (x + 20, y), (x - 25, y + 20)],
                outline="black",
                fill="white",
            )
            draw.line((x + 20, y - 25, x + 20, y + 25), fill="black", width=4)

        elif c.type == "led":

            draw.polygon(
                [(x - 25, y - 20), (x + 20, y), (x - 25, y + 20)],
                outline="black",
                fill="white",
            )
            draw.line((x + 20, y - 25, x + 20, y + 25), fill="black", width=4)

            draw.line((x + 5, y - 30, x + 25, y - 50), fill="black", width=2)
            draw.line((x + 20, y - 28, x + 40, y - 48), fill="black", width=2)

        elif c.type == "switch":

            draw.ellipse((x - 30, y - 5, x - 20, y + 5), fill="black")
            draw.ellipse((x + 20, y - 5, x + 30, y + 5), fill="black")

            if circuit.metadata.get("switch_state") == "closed":
                draw.line((x - 25, y, x + 25, y), fill="black", width=4)
            else:
                draw.line(
                    (x - 25, y, x + 20, y - 25),
                    fill="black",
                    width=4,
                )

        elif c.type == "ground":

            draw.line((x, y - 20, x, y), fill="black", width=3)
            draw.line((x - 25, y, x + 25, y), fill="black", width=3)
            draw.line((x - 15, y + 8, x + 15, y + 8), fill="black", width=3)
            draw.line((x - 7, y + 16, x + 7, y + 16), fill="black", width=3)

        # label
        draw.text(
            (x - 45, y + 35),
            label,
            fill="black",
            font=self.small,
        )