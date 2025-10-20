#!/usr/bin/env python3
"""
Digital Garden - Evolution System
Implements cellular automata and evolving patterns
"""

import random
from typing import List, Tuple


class CellularAutomata:
    """Conway's Game of Life and variations"""

    def __init__(self, width: int = 80, height: int = 40, seed: float = 0.3):
        self.width = width
        self.height = height
        self.grid = [[random.random() < seed for _ in range(width)] for _ in range(height)]

    def step(self):
        """Evolve the grid one step"""
        new_grid = [[False for _ in range(self.width)] for _ in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                neighbors = self.count_neighbors(x, y)

                # Conway's Game of Life rules
                if self.grid[y][x]:  # Cell is alive
                    new_grid[y][x] = neighbors in [2, 3]
                else:  # Cell is dead
                    new_grid[y][x] = neighbors == 3

        self.grid = new_grid

    def count_neighbors(self, x: int, y: int) -> int:
        """Count alive neighbors around a cell"""
        count = 0
        for dy in [-1, 0, 1]:
            for dx in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue

                nx = (x + dx) % self.width
                ny = (y + dy) % self.height

                if self.grid[ny][nx]:
                    count += 1

        return count

    def to_string(self, alive_char: str = '@', dead_char: str = ' ') -> str:
        """Convert grid to string"""
        result = []
        for row in self.grid:
            result.append(''.join(alive_char if cell else dead_char for cell in row))
        return '\n'.join(result)

    def add_glider(self, x: int, y: int):
        """Add a glider pattern at position"""
        pattern = [
            [False, True, False],
            [False, False, True],
            [True, True, True]
        ]

        for dy, row in enumerate(pattern):
            for dx, cell in enumerate(row):
                nx = (x + dx) % self.width
                ny = (y + dy) % self.height
                self.grid[ny][nx] = cell

    def add_pulsar(self, x: int, y: int):
        """Add a pulsar oscillator at position"""
        # Simplified pulsar pattern
        offsets = [
            (-3, -1), (-3, -2), (-3, -3),
            (3, -1), (3, -2), (3, -3),
            (-1, -3), (-2, -3),
            (1, -3), (2, -3),
            # Mirror patterns
            (-3, 1), (-3, 2), (-3, 3),
            (3, 1), (3, 2), (3, 3),
            (-1, 3), (-2, 3),
            (1, 3), (2, 3),
        ]

        for dx, dy in offsets:
            nx = (x + dx) % self.width
            ny = (y + dy) % self.height
            self.grid[ny][nx] = True


class WavePattern:
    """Evolving wave patterns with interference"""

    def __init__(self, width: int = 80, height: int = 40):
        self.width = width
        self.height = height
        self.time = 0
        self.sources = [
            (random.randint(0, width), random.randint(0, height), random.uniform(1, 3))
            for _ in range(random.randint(2, 5))
        ]

    def step(self):
        """Advance time"""
        self.time += 0.2

        # Occasionally move sources
        if random.random() < 0.1:
            idx = random.randint(0, len(self.sources) - 1)
            x, y, freq = self.sources[idx]
            x = (x + random.randint(-2, 2)) % self.width
            y = (y + random.randint(-1, 1)) % self.height
            self.sources[idx] = (x, y, freq)

    def to_string(self) -> str:
        """Render current wave pattern"""
        import math
        chars = " .:-=+*#%@"
        result = []

        for y in range(self.height):
            row = []
            for x in range(self.width):
                intensity = 0

                for sx, sy, freq in self.sources:
                    distance = math.sqrt((x - sx)**2 + (y - sy)**2 * 4)
                    intensity += math.sin(distance / freq - self.time)

                normalized = (intensity / len(self.sources) + 1) / 2
                char_idx = int(normalized * (len(chars) - 1))
                char_idx = max(0, min(len(chars) - 1, char_idx))
                row.append(chars[char_idx])

            result.append(''.join(row))

        return '\n'.join(result)


class LSystemGarden:
    """L-System based plant growth"""

    def __init__(self):
        self.axiom = "F"
        self.rules = {
            "F": "FF+[+F-F-F]-[-F+F+F]"
        }
        self.generations = 0
        self.current = self.axiom

    def grow(self):
        """Grow the plant one generation"""
        new_string = ""
        for char in self.current:
            new_string += self.rules.get(char, char)
        self.current = new_string
        self.generations += 1

    def render(self, width: int = 80, height: int = 40) -> str:
        """Render the L-System as ASCII art"""
        import math

        # Turtle graphics interpretation
        x, y = width // 2, height - 1
        angle = -math.pi / 2
        stack = []

        grid = [[' ' for _ in range(width)] for _ in range(height)]

        # Scale based on generations
        step = max(1, 10 // (self.generations + 1))
        angle_delta = math.pi / 6

        for char in self.current[:500]:  # Limit for performance
            if char == 'F':
                # Move forward
                new_x = x + step * math.cos(angle)
                new_y = y + step * math.sin(angle)

                # Draw line
                steps = max(abs(int(new_x - x)), abs(int(new_y - y)))
                for i in range(steps):
                    t = i / max(steps, 1)
                    px = int(x + (new_x - x) * t)
                    py = int(y + (new_y - y) * t)

                    if 0 <= px < width and 0 <= py < height:
                        if grid[py][px] == ' ':
                            grid[py][px] = random.choice(['|', '/', '\\', 'Y', 'I'])

                x, y = new_x, new_y

            elif char == '+':
                angle += angle_delta
            elif char == '-':
                angle -= angle_delta
            elif char == '[':
                stack.append((x, y, angle))
            elif char == ']':
                if stack:
                    x, y, angle = stack.pop()

        return '\n'.join(''.join(row) for row in grid)


class ParticleSystem:
    """Particle system for dynamic effects"""

    def __init__(self, width: int = 80, height: int = 40):
        self.width = width
        self.height = height
        self.particles = []

        # Create initial particles
        for _ in range(50):
            self.particles.append({
                'x': random.uniform(0, width),
                'y': random.uniform(0, height),
                'vx': random.uniform(-1, 1),
                'vy': random.uniform(-1, 1),
                'life': random.uniform(20, 50),
                'char': random.choice(['*', '.', '+', 'o', '°'])
            })

    def step(self):
        """Update all particles"""
        # Update existing particles
        for p in self.particles:
            p['x'] += p['vx']
            p['y'] += p['vy']

            # Wrap around
            p['x'] = p['x'] % self.width
            p['y'] = p['y'] % self.height

            # Add some randomness
            p['vx'] += random.uniform(-0.1, 0.1)
            p['vy'] += random.uniform(-0.1, 0.1)

            # Limit velocity
            p['vx'] = max(-2, min(2, p['vx']))
            p['vy'] = max(-2, min(2, p['vy']))

            p['life'] -= 1

        # Remove dead particles
        self.particles = [p for p in self.particles if p['life'] > 0]

        # Add new particles occasionally
        if random.random() < 0.3 and len(self.particles) < 100:
            self.particles.append({
                'x': random.uniform(0, self.width),
                'y': random.uniform(0, self.height),
                'vx': random.uniform(-1, 1),
                'vy': random.uniform(-1, 1),
                'life': random.uniform(20, 50),
                'char': random.choice(['*', '.', '+', 'o', '°'])
            })

    def to_string(self) -> str:
        """Render particles"""
        grid = [[' ' for _ in range(self.width)] for _ in range(self.height)]

        for p in self.particles:
            x, y = int(p['x']), int(p['y'])
            if 0 <= x < self.width and 0 <= y < self.height:
                grid[y][x] = p['char']

        return '\n'.join(''.join(row) for row in grid)


if __name__ == "__main__":
    import time

    print("=== CELLULAR AUTOMATA (Game of Life) ===\n")
    ca = CellularAutomata(width=60, height=20, seed=0.3)
    ca.add_glider(10, 10)

    for i in range(5):
        print(f"Generation {i}:")
        print(ca.to_string())
        print()
        ca.step()
        time.sleep(0.5)

    print("\n=== WAVE PATTERN ===\n")
    waves = WavePattern(width=60, height=15)
    for i in range(5):
        print(f"Time {i}:")
        print(waves.to_string())
        print()
        waves.step()
        time.sleep(0.5)

    print("\n=== L-SYSTEM PLANT GROWTH ===\n")
    plant = LSystemGarden()
    for i in range(4):
        print(f"Generation {i}:")
        print(plant.render(width=60, height=20))
        print()
        plant.grow()
        time.sleep(0.5)
