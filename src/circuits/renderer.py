from PIL import Image, ImageDraw, ImageFont


class CircuitRenderer:

    def __init__(self, width=1400, height=900):
        self.width = width
        self.height = height

        try:
            self.font = ImageFont.truetype("arial.ttf", 22)
            self.small = ImageFont.truetype("arial.ttf", 16)
            self.tiny = ImageFont.truetype("arial.ttf", 13)
        except OSError:
            self.font = ImageFont.load_default()
            self.small = ImageFont.load_default()
            self.tiny = ImageFont.load_default()

    def render(self, circuit, output_path):
        img = Image.new(
            "RGB",
            (self.width, self.height),
            "white",
        )

        draw = ImageDraw.Draw(img)

        # Grid
        for x in range(40, self.width - 40, 40):
            draw.line(
                (x, 40, x, self.height - 80),
                fill="#dddddd",
                width=1,
            )

        for y in range(40, self.height - 80, 40):
            draw.line(
                (40, y, self.width - 40, y),
                fill="#dddddd",
                width=1,
            )

        # Border
        draw.rectangle(
            (30, 30, self.width - 30, self.height - 50),
            outline="black",
            width=3,
        )

        # Title
        draw.text(
            (60, 55),
            circuit.metadata.get(
                "title",
                "TECHNICAL SCHEMATIC"
            ),
            fill="black",
            font=self.font,
        )

        # Wires
        for x1, y1, x2, y2 in circuit.wires:
            draw.line(
                (x1, y1, x2, y2),
                fill="black",
                width=4,
            )

        # Junctions
        for x, y in circuit.metadata.get(
            "junctions",
            []
        ):
            draw.ellipse(
                (x - 6, y - 6, x + 6, y + 6),
                fill="black",
            )

        # Components
        for component in circuit.components:
            self.draw_component(
                draw,
                component,
                circuit,
            )

        # Footer
        draw.text(
            (60, self.height - 70),
            f"COMPONENTS: {len(circuit.components)}",
            fill="black",
            font=self.tiny,
        )

        draw.text(
            (self.width - 500, self.height - 70),
            "VISUAL REASONING BENCHMARK",
            fill="black",
            font=self.tiny,
        )

        img.save(output_path)

        return output_path

    def draw_component(self, draw, c, circuit):

        x = c.x
        y = c.y

        # -------------------------
        # BATTERY
        # -------------------------
        if c.type == "battery":

            draw.line(
                (x, y - 35, x, y + 35),
                fill="black",
                width=5,
            )

            draw.line(
                (x + 18, y - 20, x + 18, y + 20),
                fill="black",
                width=3,
            )

        # -------------------------
        # RESISTOR
        # -------------------------
        elif c.type == "resistor":

            draw.rectangle(
                (x - 45, y - 17,
                 x + 45, y + 17),
                outline="black",
                width=3,
            )

            points = [
                (x - 45, y),
                (x - 30, y - 11),
                (x - 15, y + 11),
                (x, y - 11),
                (x + 15, y + 11),
                (x + 30, y - 11),
                (x + 45, y),
            ]

            draw.line(
                points,
                fill="black",
                width=2,
            )

        # -------------------------
        # CAPACITOR
        # -------------------------
        elif c.type == "capacitor":

            draw.line(
                (x - 8, y - 30,
                 x - 8, y + 30),
                fill="black",
                width=4,
            )

            draw.line(
                (x + 8, y - 30,
                 x + 8, y + 30),
                fill="black",
                width=4,
            )

        # -------------------------
        # DIODE
        # -------------------------
        elif c.type == "diode":

            draw.polygon(
                [
                    (x - 25, y - 20),
                    (x + 20, y),
                    (x - 25, y + 20),
                ],
                outline="black",
                fill="white",
            )

            draw.line(
                (x + 20, y - 25,
                 x + 20, y + 25),
                fill="black",
                width=4,
            )

        # -------------------------
        # LED
        # -------------------------
        elif c.type == "led":

            draw.polygon(
                [
                    (x - 25, y - 20),
                    (x + 20, y),
                    (x - 25, y + 20),
                ],
                outline="black",
                fill="white",
            )

            draw.line(
                (x + 20, y - 25,
                 x + 20, y + 25),
                fill="black",
                width=4,
            )

            draw.line(
                (x + 5, y - 30,
                 x + 25, y - 50),
                fill="black",
                width=2,
            )

            draw.line(
                (x + 20, y - 28,
                 x + 40, y - 48),
                fill="black",
                width=2,
            )

        # -------------------------
        # SWITCH
        # -------------------------
        elif c.type == "switch":

            draw.ellipse(
                (x - 30, y - 5,
                 x - 20, y + 5),
                fill="black",
            )

            draw.ellipse(
                (x + 20, y - 5,
                 x + 30, y + 5),
                fill="black",
            )

            if circuit.metadata.get(
                "switch_state"
            ) == "closed":

                draw.line(
                    (x - 25, y,
                     x + 25, y),
                    fill="black",
                    width=4,
                )

            else:

                draw.line(
                    (x - 25, y,
                     x + 20, y - 25),
                    fill="black",
                    width=4,
                )

        # -------------------------
        # GROUND
        # -------------------------
        elif c.type == "ground":

            draw.line(
                (x, y - 20,
                 x, y),
                fill="black",
                width=3,
            )

            draw.line(
                (x - 25, y,
                 x + 25, y),
                fill="black",
                width=3,
            )

            draw.line(
                (x - 15, y + 8,
                 x + 15, y + 8),
                fill="black",
                width=3,
            )

            draw.line(
                (x - 7, y + 16,
                 x + 7, y + 16),
                fill="black",
                width=3,
            )

        # -------------------------
        # LABEL
        # -------------------------

        label = c.label

        if c.value:
            label += f"  {c.value}"

        draw.text(
            (x - 45, y + 38),
            label,
            fill="black",
            font=self.small,
        )