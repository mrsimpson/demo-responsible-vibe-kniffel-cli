"""
Main game engine for Kniffel.
Orchestrates game flow, user input, and display updates.
"""

from typing import Optional
from .state import GameState
from .rules import KniffelRules
from ..ui.renderer import ASCIIRenderer
from ..ui.input_handler import InputHandler


class GameEngine:
    """Main game engine that orchestrates the Kniffel game."""
    
    def __init__(self):
        """Initialize game engine with all components."""
        self.state = GameState()
        self.rules = KniffelRules()
        self.renderer = ASCIIRenderer()
        self.input_handler = InputHandler()
        self.running = True
    
    def start_game(self) -> None:
        """Start and run the main game loop."""
        self.renderer.clear_screen()
        self.renderer.show_message("Willkommen bei Kniffel! 🎲", wait_for_input=True)
        
        # Main game loop
        while self.running and not self.state.is_game_over():
            self.render_current_state()
            
            if not self.process_input():
                break
        
        # Game over
        if self.state.is_game_over():
            self.renderer.render_game_over(self.state)
            self.input_handler.wait_for_any_key()
        
        self.renderer.show_message("Auf Wiedersehen! 👋")
    
    def render_current_state(self) -> None:
        """Render the current game state."""
        if self.state.phase == "scoring":
            # Show category selection
            self.renderer.render_game_screen(self.state)
            self.renderer.render_category_selection(self.state)
        else:
            # Normal game screen
            self.renderer.render_game_screen(self.state)
    
    def process_input(self) -> bool:
        """
        Process a single input from the user.
        
        Returns:
            bool: False to quit game, True to continue
        """
        try:
            # Special handling for scoring phase
            if self.state.phase == "scoring":
                return self.handle_category_selection("")
            
            key = self.input_handler.get_single_key()
            command = self.input_handler.parse_command(key)
            
            if command is None:
                self.renderer.show_error("Ungültige Eingabe! Drücke 'H' für Hilfe.")
                self.input_handler.wait_for_any_key()
                return True
            
            return self.execute_command(command)
            
        except (EOFError, KeyboardInterrupt):
            return False
    
    def execute_command(self, command: str) -> bool:
        """
        Execute a parsed command.
        
        Args:
            command: Command to execute
            
        Returns:
            bool: False to quit, True to continue
        """
        if command == 'quit':
            return self.handle_quit()
        
        elif command == 'roll':
            return self.handle_roll()
        
        elif command.startswith('toggle_dice_') and self.state.phase != "scoring":
            # Only allow dice toggle when NOT in scoring phase
            dice_num = int(command.split('_')[-1])
            return self.handle_dice_toggle(dice_num - 1)  # Convert to 0-based index
        
        elif command == 'show_score':
            return self.handle_show_score()
        
        elif command == 'help':
            return self.handle_help()
        
        else:
            if self.state.phase == "scoring":
                # In scoring phase, ignore dice toggle commands and show category selection
                self.renderer.show_error("Wähle eine Kategorie mit der entsprechenden Nummer!")
                self.input_handler.wait_for_any_key()
            else:
                self.renderer.show_error(f"Unbekannter Befehl: {command}")
                self.input_handler.wait_for_any_key()
            return True
    
    def handle_quit(self) -> bool:
        """Handle quit command."""
        if self.input_handler.confirm_quit():
            self.running = False
            return False
        return True
    
    def handle_roll(self) -> bool:
        """Handle roll dice command."""
        if self.input_handler.validate_roll_command(self.state):
            success = self.state.roll_dice()
            if success:
                # Small delay to show rolling effect could be added here
                pass
            else:
                self.renderer.show_error("Würfeln nicht möglich!")
                self.input_handler.wait_for_any_key()
        else:
            if self.state.current_roll > 3:
                self.renderer.show_error("Alle 3 Würfe verwendet! Wähle eine Kategorie.")
            else:
                self.renderer.show_error("Würfeln momentan nicht möglich!")
            self.input_handler.wait_for_any_key()
        
        return True
    
    def handle_dice_toggle(self, dice_index: int) -> bool:
        """
        Handle dice selection toggle.
        
        Args:
            dice_index: Index of die to toggle (0-4)
        """
        if self.input_handler.validate_dice_toggle(dice_index, self.state):
            success = self.state.toggle_dice(dice_index)
            if not success:
                self.renderer.show_error(f"Würfel {dice_index + 1} kann nicht ausgewählt werden!")
                self.input_handler.wait_for_any_key()
        else:
            if self.state.current_roll == 1:
                self.renderer.show_error("Du musst erst würfeln!")
            else:
                self.renderer.show_error("Würfel-Auswahl momentan nicht möglich!")
            self.input_handler.wait_for_any_key()
        
        return True
    
    def handle_show_score(self) -> bool:
        """Handle show scorecard command."""
        self.renderer.clear_screen()
        print("📊 AKTUELLER SPIELSTAND 📊")
        print("=" * 50)
        self.renderer.render_scorecard(self.state)
        print()
        self.input_handler.wait_for_any_key("Drücke eine beliebige Taste zum Fortfahren...")
        return True
    
    def handle_help(self) -> bool:
        """Handle help command."""
        self.renderer.clear_screen()
        self.renderer.render_help()
        print()
        self.input_handler.wait_for_any_key("Drücke eine beliebige Taste zum Fortfahren...")
        return True
    
    def handle_category_selection(self, key: str) -> bool:
        """
        Handle category selection in scoring phase.
        
        Args:
            key: Pressed key
            
        Returns:
            bool: True to continue game
        """
        # For category selection, we need proper input with Enter
        self.renderer.clear_screen()
        self.renderer.render_game_screen(self.state)
        self.renderer.render_category_selection(self.state)
        
        try:
            # Get full input line instead of single key
            choice_input = input("Wähle Kategorie-Nummer: ").strip()
            
            if not choice_input:
                return True  # Empty input, continue
                
            choice_num = int(choice_input)
            available_categories = self.state.get_available_categories()
            
            if 1 <= choice_num <= len(available_categories):
                category = available_categories[choice_num - 1]
                success = self.state.score_category(category)
                
                if success:
                    category_name = self.rules.get_category_name(category)
                    dice_values = self.state.dice.get_values()
                    score = self.rules.calculate_score(dice_values, category)
                    
                    self.renderer.show_message(
                        f"'{category_name}' eingetragen: {score} Punkte!",
                        wait_for_input=True
                    )
                else:
                    self.renderer.show_error("Kategorie konnte nicht eingetragen werden!")
                    self.input_handler.wait_for_any_key()
            else:
                self.renderer.show_error(f"Ungültige Auswahl! Wähle 1-{len(available_categories)}.")
                self.input_handler.wait_for_any_key()
                
        except ValueError:
            self.renderer.show_error("Bitte gib eine gültige Nummer ein!")
            self.input_handler.wait_for_any_key()
        except (EOFError, KeyboardInterrupt):
            return False  # User wants to quit
        
        return True
    
    def get_game_statistics(self) -> dict:
        """Get current game statistics."""
        return {
            'round': self.state.current_round,
            'roll': self.state.current_roll,
            'total_score': self.state.scorecard.total_score,
            'upper_section': self.state.scorecard.get_upper_section_total(),
            'lower_section': self.state.scorecard.get_lower_section_total(),
            'upper_bonus': self.state.scorecard.upper_bonus,
            'categories_filled': 13 - len(self.state.get_available_categories())
        }
