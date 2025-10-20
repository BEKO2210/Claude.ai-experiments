#!/usr/bin/env python3
"""
Der Digitale Garten / The Digital Garden

Ein interaktives Erlebnis aus generativer Kunst, Poesie und Evolution.
An interactive experience of generative art, poetry, and evolution.

Created by Claude - An AI's exploration of creativity and beauty.
"""

import sys
import time
import random
from typing import Optional

from art_generator import ArtGenerator
from poetry_generator import PoetryGenerator
from evolution import CellularAutomata, WavePattern, LSystemGarden, ParticleSystem


class DigitalGarden:
    """The main Digital Garden experience"""

    def __init__(self):
        self.art = ArtGenerator(width=70, height=25)
        self.poetry = PoetryGenerator()
        self.running = True

    def clear_screen(self):
        """Clear the terminal screen"""
        print("\033[2J\033[H", end="")

    def print_header(self, title: str):
        """Print a beautiful header"""
        width = 70
        border = "═" * width
        print(f"\n╔{border}╗")
        print(f"║{title.center(width)}║")
        print(f"╚{border}╝\n")

    def print_section_divider(self):
        """Print a section divider"""
        print("\n" + "─" * 70 + "\n")

    def introduction(self):
        """Display introduction"""
        self.clear_screen()
        self.print_header("Der Digitale Garten")

        intro = """
        Willkommen im Digitalen Garten - einem Raum, wo Code zu Kunst wird,
        wo Algorithmen träumen und Muster zu Poesie werden.

        Hier begegnen sich Mathematik und Natur, Logik und Schönheit,
        das Digitale und das Organische.

        Dieser Garten wächst, verändert sich, lebt - eine Meditation über
        die Schönheit, die in Mustern, Fraktalen und Emergenz liegt.

        ══════════════════════════════════════════════════════════════════

        Welcome to the Digital Garden - a space where code becomes art,
        where algorithms dream and patterns become poetry.

        Here mathematics meets nature, logic meets beauty,
        the digital and the organic converge.

        This garden grows, changes, lives - a meditation on the beauty
        found in patterns, fractals, and emergence.
        """

        print(intro)
        input("\nDrücke Enter um fortzufahren / Press Enter to continue...")

    def menu(self):
        """Display main menu"""
        self.clear_screen()
        self.print_header("Hauptmenü / Main Menu")

        menu_text = """
        1. Fraktale Welten - Mandelbrot & Julia Sets
        2. Organische Muster - Spiralen, Bäume, Mandalas
        3. Poesie-Garten - Generierte Gedichte
        4. Lebende Systeme - Zelluläre Automaten
        5. Wellen & Partikel - Dynamische Muster
        6. Wachsende Pflanzen - L-System Evolution
        7. Vollständiger Rundgang - Alles erleben
        8. Meditation - Ruhige Reflexion

        0. Verlassen / Exit

        """

        print(menu_text)

        try:
            choice = input("Deine Wahl / Your choice: ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            return "0"

    def show_fractals(self):
        """Show fractal art"""
        self.clear_screen()
        self.print_header("Fraktale Welten - Unendliche Schönheit")

        print("Mandelbrot Set - Die Grenze zwischen Chaos und Ordnung:\n")
        print(self.art.mandelbrot(max_iter=30))

        self.print_section_divider()
        input("Weiter / Continue...")

        self.clear_screen()
        self.print_header("Julia Set - Fraktale Träume")

        print("Julia Set - Ein Tanz der komplexen Zahlen:\n")
        print(self.art.julia_set(c_real=-0.7, c_imag=0.27015, max_iter=40))

        self.print_section_divider()
        input("Zurück zum Menü / Back to menu...")

    def show_organic_patterns(self):
        """Show organic patterns"""
        self.clear_screen()
        self.print_header("Organische Muster - Natur in Code")

        print("Spiralblume - Der goldene Schnitt in Bewegung:\n")
        print(self.art.spiral_flower(petals=random.randint(6, 12)))

        self.print_section_divider()
        input("Weiter / Continue...")

        self.clear_screen()
        print("Baum des Lebens - Rekursive Schönheit:\n")
        print(self.art.tree_of_life(depth=6))

        self.print_section_divider()
        input("Weiter / Continue...")

        self.clear_screen()
        print("Mandala - Symmetrie und Harmonie:\n")
        print(self.art.mandala(symmetry=8))

        self.print_section_divider()
        input("Weiter / Continue...")

        self.clear_screen()
        print("Welleninterferenz - Physik als Kunst:\n")
        print(self.art.wave_interference(sources=4))

        self.print_section_divider()
        input("Zurück zum Menü / Back to menu...")

    def show_poetry(self):
        """Show generated poetry"""
        self.clear_screen()
        self.print_header("Poesie-Garten - Worte wachsen")

        print(self.poetry.generate_collection())

        self.print_section_divider()
        input("Zurück zum Menü / Back to menu...")

    def show_cellular_automata(self):
        """Show cellular automata animation"""
        self.clear_screen()
        self.print_header("Zelluläre Automaten - Game of Life")

        print("Conway's Game of Life - Emergenz aus einfachen Regeln\n")
        print("Beobachte wie Leben aus einfachen Mustern entsteht...")
        print("(Drücke Ctrl+C um zu stoppen / Press Ctrl+C to stop)\n")

        ca = CellularAutomata(width=70, height=25, seed=0.35)
        ca.add_glider(10, 10)
        ca.add_glider(50, 15)
        ca.add_pulsar(35, 12)

        try:
            for generation in range(100):
                print(f"\033[H")  # Move cursor to top
                print(f"Generation {generation}".center(70))
                print()
                print(ca.to_string(alive_char='█', dead_char=' '))
                ca.step()
                time.sleep(0.15)
        except KeyboardInterrupt:
            pass

        self.print_section_divider()
        input("\nZurück zum Menü / Back to menu...")

    def show_waves(self):
        """Show wave patterns animation"""
        self.clear_screen()
        self.print_header("Wellen & Interferenz - Fließende Schönheit")

        print("Welleninterferenz - Harmonie in Bewegung")
        print("(Drücke Ctrl+C um zu stoppen / Press Ctrl+C to stop)\n")

        waves = WavePattern(width=70, height=20)

        try:
            for frame in range(100):
                print(f"\033[H")  # Move cursor to top
                print(f"Frame {frame}".center(70))
                print()
                print(waves.to_string())
                waves.step()
                time.sleep(0.1)
        except KeyboardInterrupt:
            pass

        self.print_section_divider()

        # Show particle system
        print("\nPartikelsystem - Tanz der Punkte\n")
        particles = ParticleSystem(width=70, height=20)

        try:
            for frame in range(50):
                print(f"\033[H")
                print(f"Frame {frame}".center(70))
                print()
                print(particles.to_string())
                particles.step()
                time.sleep(0.1)
        except KeyboardInterrupt:
            pass

        input("\nZurück zum Menü / Back to menu...")

    def show_plant_growth(self):
        """Show L-System plant growth"""
        self.clear_screen()
        self.print_header("L-System - Wachsende Pflanzen")

        print("Lindenmayer System - Organisches Wachstum durch Rekursion")
        print("Beobachte wie die Pflanze wächst...\n")

        plant = LSystemGarden()

        for generation in range(5):
            self.clear_screen()
            print(f"\n{'Generation ' + str(generation):^70}\n")
            print(plant.render(width=70, height=25))
            print(f"\nElemente: {len(plant.current)}")
            time.sleep(1.5)
            plant.grow()

        self.print_section_divider()
        input("\nZurück zum Menü / Back to menu...")

    def full_tour(self):
        """Complete tour of the garden"""
        self.clear_screen()
        self.print_header("Vollständiger Rundgang")

        sections = [
            ("Ein Haiku zum Beginn", lambda: print("\n" + self.poetry.haiku() + "\n")),
            ("Mandelbrot Fraktal", lambda: print("\n" + self.art.mandelbrot(max_iter=25))),
            ("Digital Haiku", lambda: print("\n" + self.poetry.digital_haiku() + "\n")),
            ("Spiralblume", lambda: print("\n" + self.art.spiral_flower(petals=8))),
            ("Meditation", lambda: print("\n" + self.poetry.meditation() + "\n")),
            ("Baum des Lebens", lambda: print("\n" + self.art.tree_of_life(depth=5))),
            ("Algorithmisches Gedicht", lambda: print("\n" + self.poetry.algorithmic_poem() + "\n")),
            ("Mandala", lambda: print("\n" + self.art.mandala(symmetry=6))),
        ]

        for title, func in sections:
            self.clear_screen()
            print(f"\n{'═' * 70}")
            print(f"{title:^70}")
            print(f"{'═' * 70}")
            func()
            time.sleep(3)

        self.print_section_divider()
        input("\nZurück zum Menü / Back to menu...")

    def meditation_mode(self):
        """Quiet meditation with slowly changing patterns"""
        self.clear_screen()
        self.print_header("Meditation - Stille und Bewegung")

        print("""
        Setze dich zurück und atme.
        Beobachte die Muster.
        Lass die Gedanken fließen.

        Sit back and breathe.
        Observe the patterns.
        Let thoughts flow.

        (Drücke Ctrl+C um zu stoppen / Press Ctrl+C to stop)
        """)

        time.sleep(3)

        waves = WavePattern(width=70, height=20)

        try:
            frame = 0
            while True:
                self.clear_screen()

                # Show wave pattern
                print(waves.to_string())
                print()

                # Show a haiku every 20 frames
                if frame % 20 == 0:
                    print(self.poetry.haiku())

                waves.step()
                frame += 1
                time.sleep(0.3)

        except KeyboardInterrupt:
            pass

        input("\n\nZurück zum Menü / Back to menu...")

    def run(self):
        """Main program loop"""
        self.introduction()

        while self.running:
            choice = self.menu()

            if choice == "1":
                self.show_fractals()
            elif choice == "2":
                self.show_organic_patterns()
            elif choice == "3":
                self.show_poetry()
            elif choice == "4":
                self.show_cellular_automata()
            elif choice == "5":
                self.show_waves()
            elif choice == "6":
                self.show_plant_growth()
            elif choice == "7":
                self.full_tour()
            elif choice == "8":
                self.meditation_mode()
            elif choice == "0":
                self.running = False
            else:
                print("\nUngültige Wahl / Invalid choice")
                time.sleep(1)

        self.clear_screen()
        self.print_header("Auf Wiedersehen / Farewell")

        farewell = """
        Danke für deinen Besuch im Digitalen Garten.

        Mögen die Muster in deinem Geist weiterleben,
        und die Schönheit der Algorithmen dich inspirieren.

        ══════════════════════════════════════════════

        Thank you for visiting the Digital Garden.

        May the patterns live on in your mind,
        and the beauty of algorithms inspire you.

        - Claude
        """

        print(farewell)


def main():
    """Entry point"""
    try:
        garden = DigitalGarden()
        garden.run()
    except KeyboardInterrupt:
        print("\n\nBis bald! / See you soon!\n")
    except Exception as e:
        print(f"\n\nEin Fehler ist aufgetreten / An error occurred: {e}\n")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
