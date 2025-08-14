"""
ASCII rendering system for Kniffel game.
Handles all display output including dice, scorecard, and status messages.
"""

import os
from typing import List
from ..game.state import GameState
from ..game.rules import KniffelRules
from .ascii_art import ASCIIArt


class ASCIIRenderer:
    """Handles all ASCII rendering for the game."""
    
    def __init__(self):
        """Initialize renderer."""
        self.rules = KniffelRules()
    
    def clear_screen(self) -> None:
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def render_game_screen(self, game_state: GameState) -> None:
        """
        Render the complete game screen.
        
        Args:
            game_state: Current game state
        """
        self.clear_screen()
        
        # Game title and round info
        print("🎲 KNIFFEL 🎲")
        print("=" * 50)
        print(f"{game_state.get_round_info()}")
        print()
        
        # Dice display
        dice_lines = ASCIIArt.get_dice_display(
            game_state.dice.get_values(),
            game_state.dice.selected
        )
        
        print("Würfel (1-5 zum Auswählen, SPACE zum Würfeln):")
        for line in dice_lines:
            print(line)
        
        # Dice numbers
        numbers_line = ASCIIArt.get_dice_numbers(5, game_state.dice.selected)
        print(numbers_line)
        print()
        
        # Phase info and commands
        print(game_state.get_phase_info())
        print()
        print("Befehle: S=Score | H=Hilfe | Q=Beenden")
        print("=" * 50)
    
    def render_scorecard(self, game_state: GameState) -> None:
        """
        Render the complete scorecard.
        
        Args:
            game_state: Current game state
        """
        scorecard = game_state.scorecard
        
        # Header
        header_lines = ASCIIArt.get_scorecard_header()
        for line in header_lines:
            print(line)
        
        # Upper section
        upper_total = 0
        for category in KniffelRules.UPPER_SECTION:
            score = scorecard.scores[category]
            filled = score is not None
            display_score = score if filled else 0
            upper_total += display_score
            
            name = self.rules.get_category_name(category)
            line = ASCIIArt.format_scorecard_line(name, filled, display_score)
            print(line)
        
        # Upper section totals
        print(ASCIIArt.get_scorecard_separator())
        print(f"║ {'Summe Oben:':<19} │   │{upper_total:>6} ║")
        print(f"║ {'Bonus (≥63):':<19} │   │{scorecard.upper_bonus:>6} ║")
        
        # Lower section
        print(ASCIIArt.get_scorecard_separator())
        for category in KniffelRules.LOWER_SECTION:
            score = scorecard.scores[category]
            filled = score is not None
            display_score = score if filled else 0
            
            name = self.rules.get_category_name(category)
            line = ASCIIArt.format_scorecard_line(name, filled, display_score)
            print(line)
        
        # Final total
        print(ASCIIArt.get_scorecard_separator())
        print(f"║ {'GESAMT:':<19} │   │{scorecard.total_score:>6} ║")
        print(ASCIIArt.get_scorecard_footer())
    
    def render_category_selection(self, game_state: GameState) -> None:
        """
        Render category selection screen.
        
        Args:
            game_state: Current game state
        """
        print("\nVerfügbare Kategorien:")
        print("-" * 30)
        
        available = game_state.get_available_categories()
        dice_values = game_state.dice.get_values()
        
        for i, category in enumerate(available, 1):
            name = self.rules.get_category_name(category)
            potential_score = self.rules.calculate_score(dice_values, category)
            print(f"{i:2d}. {name:<15} ({potential_score:2d} Punkte)")
        
        print("\nGib die Nummer der gewünschten Kategorie ein:")
    
    def render_help(self) -> None:
        """Render help screen."""
        help_lines = ASCIIArt.get_help_text()
        for line in help_lines:
            print(line)
    
    def render_game_over(self, game_state: GameState) -> None:
        """
        Render game over screen.
        
        Args:
            game_state: Final game state
        """
        self.clear_screen()
        print("🎉 SPIEL BEENDET! 🎉")
        print("=" * 50)
        print()
        
        self.render_scorecard(game_state)
        
        print()
        print(f"Deine Endpunktzahl: {game_state.get_final_score()} Punkte")
        
        # Simple rating
        final_score = game_state.get_final_score()
        if final_score >= 300:
            rating = "Ausgezeichnet! 🏆"
        elif final_score >= 250:
            rating = "Sehr gut! 🥈"
        elif final_score >= 200:
            rating = "Gut gespielt! 🥉"
        else:
            rating = "Weiter üben! 💪"
        
        print(f"Bewertung: {rating}")
        print()
        print("Drücke eine beliebige Taste zum Beenden...")
    
    def show_message(self, message: str, wait_for_input: bool = False) -> None:
        """
        Show a message to the user.
        
        Args:
            message: Message to display
            wait_for_input: Whether to wait for user input
        """
        print(f"\n>>> {message}")
        if wait_for_input:
            input("Drücke Enter zum Fortfahren...")
    
    def show_error(self, error_message: str) -> None:
        """
        Show an error message.
        
        Args:
            error_message: Error message to display
        """
        print(f"\n❌ Fehler: {error_message}")
    
    def render_dice_only(self, game_state: GameState) -> None:
        """
        Render only the dice (for quick updates).
        
        Args:
            game_state: Current game state
        """
        dice_lines = ASCIIArt.get_dice_display(
            game_state.dice.get_values(),
            game_state.dice.selected
        )
        
        for line in dice_lines:
            print(line)
        
        numbers_line = ASCIIArt.get_dice_numbers(5, game_state.dice.selected)
        print(numbers_line)
