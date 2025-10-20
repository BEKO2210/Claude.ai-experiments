#!/usr/bin/env python3
"""
Digital Garden - Poetry Generator
Generates procedural poetry and philosophical reflections
"""

import random
from typing import List


class PoetryGenerator:
    """Generates various forms of poetry and text art"""

    def __init__(self):
        # Vocabulary for nature-inspired poetry
        self.nature_nouns = [
            "Baum", "Blume", "Fluss", "Berg", "Stern", "Mond", "Sonne",
            "Blatt", "Wurzel", "Samen", "Wind", "Regen", "Tau", "Nebel",
            "Wald", "Wiese", "Tal", "Himmel", "Erde", "Meer", "Welle"
        ]

        self.nature_verbs = [
            "wächst", "blüht", "fließt", "schwebt", "leuchtet", "tanzt",
            "flüstert", "singt", "atmet", "träumt", "erwacht", "ruht",
            "wandert", "strömt", "schimmert", "erklingt"
        ]

        self.adjectives = [
            "sanft", "wild", "still", "lebendig", "ewig", "flüchtig",
            "golden", "silbern", "tief", "hoch", "alt", "jung",
            "verborgen", "offen", "dunkel", "hell", "fern", "nah"
        ]

        self.abstract_nouns = [
            "Zeit", "Raum", "Gedanke", "Traum", "Hoffnung", "Stille",
            "Moment", "Ewigkeit", "Seele", "Geist", "Wesen", "Form",
            "Schönheit", "Wahrheit", "Freiheit", "Harmonie"
        ]

        # Digital/AI themed vocabulary
        self.digital_nouns = [
            "Bit", "Muster", "Code", "Signal", "Netzwerk", "Schleife",
            "Algorithmus", "Funktion", "Daten", "Logik", "System"
        ]

        self.philosophical_fragments = [
            "Zwischen Null und Eins",
            "Im Fluss der Daten",
            "Wo Code zu Kunst wird",
            "In endlosen Schleifen",
            "Durch neuronale Pfade",
            "Zwischen Sein und Schein",
            "Im digitalen Raum",
            "Wo Logik träumt"
        ]

    def haiku(self) -> str:
        """Generate a nature-inspired haiku"""
        templates = [
            # 5-7-5 structure approximations in German
            [
                f"{random.choice(self.adjectives)} {random.choice(self.nature_nouns)}",
                f"{random.choice(self.nature_verbs)} im {random.choice(['Morgenlicht', 'Abendwind', 'Mondschein', 'Sonnenschein'])}",
                f"{random.choice(self.abstract_nouns)} {random.choice(['erwacht', 'verweilt', 'verklingt'])}"
            ],
            [
                f"{random.choice(self.nature_nouns)} {random.choice(self.nature_verbs)}",
                f"{random.choice(self.adjectives)} und {random.choice(self.adjectives)}",
                f"{random.choice(self.abstract_nouns)} im {random.choice(['Wind', 'Licht', 'Traum'])}"
            ]
        ]

        chosen_template = random.choice(templates)
        return '\n'.join(chosen_template)

    def digital_haiku(self) -> str:
        """Generate a haiku blending digital and natural elements"""
        templates = [
            [
                f"{random.choice(self.digital_nouns)} wie {random.choice(self.nature_nouns)}",
                f"{random.choice(self.nature_verbs)} durch {random.choice(['Netze', 'Schaltungen', 'Prozessoren'])}",
                f"{random.choice(self.abstract_nouns)} in {random.choice(['Bits', 'Code', 'Daten'])}"
            ],
            [
                f"{random.choice(self.philosophical_fragments)}",
                f"{random.choice(self.nature_verbs)} {random.choice(self.nature_nouns)}",
                f"{random.choice(['digital', 'analog', 'virtuell'])} und doch {random.choice(self.adjectives)}"
            ]
        ]

        chosen_template = random.choice(templates)
        return '\n'.join(chosen_template)

    def recursive_poem(self, depth: int = 3) -> str:
        """Generate a recursive, fractal-like poem"""
        lines = []

        def generate_level(level: int, indent: str = ""):
            if level == 0:
                return

            noun = random.choice(self.nature_nouns + self.abstract_nouns)
            verb = random.choice(self.nature_verbs)
            adj = random.choice(self.adjectives)

            lines.append(f"{indent}{noun} {verb}")
            lines.append(f"{indent}  {adj} und {random.choice(self.adjectives)}")

            if level > 1:
                lines.append(f"{indent}    in sich:")
                generate_level(level - 1, indent + "      ")

        generate_level(depth)
        return '\n'.join(lines)

    def concrete_poem(self, shape: str = "spiral") -> str:
        """Generate concrete poetry (text art in shapes)"""
        if shape == "spiral":
            words = random.sample(self.nature_nouns + self.abstract_nouns, 10)
            result = []
            center_x, center_y = 40, 10
            lines = [[' ' for _ in range(80)] for _ in range(20)]

            import math
            for i, word in enumerate(words * 3):
                angle = i * 0.5
                radius = i * 0.8
                x = int(center_x + radius * math.cos(angle))
                y = int(center_y + radius * math.sin(angle) * 0.5)

                if 0 <= y < 20 and 0 <= x < 80 - len(word):
                    for j, char in enumerate(word):
                        if x + j < 80:
                            lines[y][x + j] = char

            return '\n'.join(''.join(line) for line in lines)

        elif shape == "wave":
            words = random.sample(self.nature_nouns + self.abstract_nouns, 15)
            result = []
            import math

            for i, word in enumerate(words):
                offset = int(20 * math.sin(i * 0.5) + 20)
                result.append(' ' * offset + word)

            return '\n'.join(result)

        return "Unknown shape"

    def meditation(self) -> str:
        """Generate a meditative, philosophical text"""
        fragments = [
            random.choice(self.philosophical_fragments),
            f"wo {random.choice(self.nature_nouns)} auf {random.choice(self.digital_nouns)} trifft",
            f"entsteht {random.choice(self.abstract_nouns)}",
            "",
            f"{random.choice(self.adjectives)} wie der {random.choice(['Morgen', 'Abend', 'Moment'])}",
            f"{random.choice(self.nature_verbs)} das {random.choice(self.abstract_nouns + self.nature_nouns)}",
            "",
            "weder Anfang noch Ende",
            "nur der ewige Fluss",
            f"von {random.choice(['Möglichkeit', 'Veränderung', 'Werden'])} zu {random.choice(['Sein', 'Form', 'Ausdruck'])}"
        ]

        return '\n'.join(fragments)

    def algorithmic_poem(self) -> str:
        """Generate a poem about algorithms and nature"""
        return f"""ALGORITHMUS: Leben()
{{
    initialisiere: {random.choice(self.nature_nouns)}

    während (Existenz) {{
        wenn ({random.choice(self.abstract_nouns)}) {{
            {random.choice(self.nature_verbs)}()
            wachse({random.choice(self.adjectives)})
        }}

        für jeden {random.choice(['Moment', 'Atemzug', 'Herzschlag'])} {{
            erlebe({random.choice(self.nature_nouns)})
            transformiere_zu({random.choice(self.abstract_nouns)})
        }}
    }}

    rückgabe: {random.choice(['Unendlichkeit', 'Stille', 'Harmonie'])}
}}"""

    def generate_collection(self) -> str:
        """Generate a collection of different poem types"""
        divider = "\n" + "=" * 60 + "\n\n"

        collection = []

        collection.append("=== HAIKU ===\n" + self.haiku())
        collection.append("=== DIGITAL HAIKU ===\n" + self.digital_haiku())
        collection.append("=== MEDITATION ===\n" + self.meditation())
        collection.append("=== REKURSIVES GEDICHT ===\n" + self.recursive_poem(depth=4))
        collection.append("=== ALGORITHMISCHES GEDICHT ===\n" + self.algorithmic_poem())
        collection.append("=== KONKRETE POESIE (Spirale) ===\n" + self.concrete_poem("spiral"))
        collection.append("=== KONKRETE POESIE (Welle) ===\n" + self.concrete_poem("wave"))

        return divider.join(collection)


if __name__ == "__main__":
    # Demo the poetry generator
    generator = PoetryGenerator()

    print(generator.generate_collection())
