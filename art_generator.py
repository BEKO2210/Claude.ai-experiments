#!/usr/bin/env python3
"""
Digital Garden - ASCII Art Generator
Generates fractals, patterns, and nature-inspired art
"""

import math
import random
from typing import List, Tuple


class ArtGenerator:
    """Generates various forms of ASCII art and patterns"""

    def __init__(self, width: int = 80, height: int = 40):
        self.width = width
        self.height = height

    def mandelbrot(self, max_iter: int = 50) -> str:
        """Generate a Mandelbrot fractal"""
        result = []
        chars = " .:-=+*#%@"

        for y in range(self.height):
            row = []
            for x in range(self.width):
                # Map pixel to complex plane
                c = complex(
                    (x - self.width/2) * 3.5 / self.width,
                    (y - self.height/2) * 2.0 / self.height
                )
                z = 0
                iterations = 0

                while abs(z) < 2 and iterations < max_iter:
                    z = z*z + c
                    iterations += 1

                char_idx = min(iterations * len(chars) // max_iter, len(chars) - 1)
                row.append(chars[char_idx])

            result.append(''.join(row))

        return '\n'.join(result)

    def julia_set(self, c_real: float = -0.7, c_imag: float = 0.27015, max_iter: int = 50) -> str:
        """Generate a Julia set fractal"""
        result = []
        chars = " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

        for y in range(self.height):
            row = []
            for x in range(self.width):
                # Map pixel to complex plane
                zx = (x - self.width/2) * 3.0 / self.width
                zy = (y - self.height/2) * 2.0 / self.height
                z = complex(zx, zy)
                c = complex(c_real, c_imag)

                iterations = 0
                while abs(z) < 2 and iterations < max_iter:
                    z = z*z + c
                    iterations += 1

                char_idx = min(iterations * len(chars) // max_iter, len(chars) - 1)
                row.append(chars[char_idx])

            result.append(''.join(row))

        return '\n'.join(result)

    def spiral_flower(self, petals: int = 8) -> str:
        """Generate a spiral flower pattern"""
        result = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        center_x, center_y = self.width // 2, self.height // 2

        chars = ".*+o0O@"

        for angle in range(0, 360 * 3, 2):
            rad = math.radians(angle)
            r = (angle / 10) % (min(self.width, self.height * 2) // 2)

            # Create petal effect
            petal_mod = math.sin(petals * rad) * 0.3 + 1
            r *= petal_mod

            x = int(center_x + r * math.cos(rad))
            y = int(center_y + r * math.sin(rad) * 0.5)  # Compensate for character aspect ratio

            if 0 <= x < self.width and 0 <= y < self.height:
                char_idx = int(angle / 360 / 3 * len(chars)) % len(chars)
                result[y][x] = chars[char_idx]

        return '\n'.join(''.join(row) for row in result)

    def tree_of_life(self, depth: int = 5) -> str:
        """Generate a recursive tree pattern"""
        result = [[' ' for _ in range(self.width)] for _ in range(self.height)]

        def draw_branch(x: float, y: float, angle: float, length: float, depth: int):
            if depth == 0 or length < 1:
                return

            # Calculate end point
            end_x = x + length * math.cos(angle)
            end_y = y + length * math.sin(angle)

            # Draw line
            steps = int(length * 2)
            for i in range(steps):
                t = i / max(steps, 1)
                px = int(x + (end_x - x) * t)
                py = int(y + (end_y - y) * t)

                if 0 <= px < self.width and 0 <= py < self.height:
                    chars = ['|', '/', '\\', 'Y', 'V', '*', '@']
                    char = chars[min(depth, len(chars) - 1)]
                    result[py][px] = char

            # Recursively draw branches
            new_length = length * 0.67
            angle_offset = math.pi / 6

            draw_branch(end_x, end_y, angle - angle_offset, new_length, depth - 1)
            draw_branch(end_x, end_y, angle + angle_offset, new_length, depth - 1)

        # Start from bottom center
        start_x = self.width // 2
        start_y = self.height - 1
        initial_length = self.height // 3

        draw_branch(start_x, start_y, -math.pi/2, initial_length, depth)

        return '\n'.join(''.join(row) for row in result)

    def wave_interference(self, sources: int = 3) -> str:
        """Generate wave interference patterns"""
        result = []
        chars = " .:-=+*#%@"

        # Random wave sources
        wave_sources = [
            (random.randint(0, self.width), random.randint(0, self.height))
            for _ in range(sources)
        ]

        for y in range(self.height):
            row = []
            for x in range(self.width):
                # Calculate interference
                intensity = 0
                for sx, sy in wave_sources:
                    distance = math.sqrt((x - sx)**2 + (y - sy)**2 * 4)  # Aspect ratio
                    intensity += math.sin(distance / 3)

                # Normalize and map to character
                normalized = (intensity / sources + 1) / 2
                char_idx = int(normalized * (len(chars) - 1))
                row.append(chars[char_idx])

            result.append(''.join(row))

        return '\n'.join(result)

    def mandala(self, symmetry: int = 8) -> str:
        """Generate a mandala pattern with rotational symmetry"""
        result = [[' ' for _ in range(self.width)] for _ in range(self.height)]
        center_x, center_y = self.width // 2, self.height // 2

        chars = ".:-=+*#@"

        # Generate one segment and rotate it
        for angle_seg in range(0, 360, 360 // symmetry):
            for r in range(0, min(self.width, self.height * 2) // 2):
                for a in range(0, 360 // symmetry, 5):
                    total_angle = math.radians(angle_seg + a)

                    # Create interesting patterns based on radius
                    pattern = math.sin(r / 3) * math.cos(a / 10)
                    if pattern > 0.5 or (r % 5 == 0):
                        x = int(center_x + r * math.cos(total_angle))
                        y = int(center_y + r * math.sin(total_angle) * 0.5)

                        if 0 <= x < self.width and 0 <= y < self.height:
                            char_idx = (r // 3) % len(chars)
                            result[y][x] = chars[char_idx]

        return '\n'.join(''.join(row) for row in result)


if __name__ == "__main__":
    # Demo the art generator
    generator = ArtGenerator(width=80, height=30)

    print("=== MANDELBROT FRACTAL ===")
    print(generator.mandelbrot())
    print("\n\n=== JULIA SET ===")
    print(generator.julia_set())
    print("\n\n=== SPIRAL FLOWER ===")
    print(generator.spiral_flower(petals=12))
    print("\n\n=== TREE OF LIFE ===")
    print(generator.tree_of_life(depth=6))
    print("\n\n=== WAVE INTERFERENCE ===")
    print(generator.wave_interference(sources=4))
    print("\n\n=== MANDALA ===")
    print(generator.mandala(symmetry=8))
