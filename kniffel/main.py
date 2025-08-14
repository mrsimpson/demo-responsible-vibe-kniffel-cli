#!/usr/bin/env python3
"""
Main entry point for Kniffel CLI game.
"""

import sys
import os

# Add the parent directory to the path so we can import kniffel modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kniffel.game.engine import GameEngine


def main():
    """Main function to start the Kniffel game."""
    try:
        print("🎲 Kniffel - Das klassische Würfelspiel 🎲")
        print("=" * 50)
        print("Entwickelt mit Python und ASCII-Art")
        print("Drücke Ctrl+C jederzeit zum Beenden")
        print("=" * 50)
        print()
        
        # Create and start game engine
        game = GameEngine()
        game.start_game()
        
    except KeyboardInterrupt:
        print("\n\n👋 Spiel durch Benutzer beendet. Auf Wiedersehen!")
    except Exception as e:
        print(f"\n❌ Ein unerwarteter Fehler ist aufgetreten: {e}")
        print("Bitte starte das Spiel erneut.")
        sys.exit(1)


if __name__ == "__main__":
    main()
