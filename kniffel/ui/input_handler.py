"""
Input handling system for Kniffel game.
Processes keyboard input and validates commands.
"""

import sys
import tty
import termios
from typing import Optional, Dict, Callable
from ..game.state import GameState


class InputHandler:
    """Handles keyboard input and command processing."""
    
    def __init__(self):
        """Initialize input handler with command mappings."""
        self.commands: Dict[str, str] = {
            ' ': 'roll',
            's': 'show_score',
            'S': 'show_score',
            'q': 'quit',
            'Q': 'quit',
            'h': 'help',
            'H': 'help',
            '1': 'toggle_dice_1',
            '2': 'toggle_dice_2', 
            '3': 'toggle_dice_3',
            '4': 'toggle_dice_4',
            '5': 'toggle_dice_5',
            '\x03': 'quit',  # Ctrl+C
            '\x1b': 'quit'   # Escape
        }
    
    def get_single_key(self) -> str:
        """
        Get a single keypress without requiring Enter.
        Works on Unix-like systems.
        
        Returns:
            str: The pressed key
        """
        try:
            # Save terminal settings
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            
            # Set terminal to raw mode
            tty.setraw(sys.stdin.fileno())
            
            # Read single character
            key = sys.stdin.read(1)
            
            return key
        except:
            # Fallback for systems where raw input doesn't work
            return input().strip()[:1] if input().strip() else ' '
        finally:
            # Restore terminal settings
            try:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            except:
                pass
    
    def get_input_fallback(self) -> str:
        """
        Fallback input method for systems without raw terminal access.
        
        Returns:
            str: User input (first character)
        """
        try:
            user_input = input("Eingabe: ").strip()
            return user_input[0] if user_input else ' '
        except (EOFError, KeyboardInterrupt):
            return 'q'
    
    def parse_command(self, key: str) -> Optional[str]:
        """
        Parse a key press into a command.
        
        Args:
            key: The pressed key
            
        Returns:
            Optional[str]: Command name or None if invalid
        """
        return self.commands.get(key)
    
    def validate_roll_command(self, game_state: GameState) -> bool:
        """
        Validate if roll command is allowed.
        
        Args:
            game_state: Current game state
            
        Returns:
            bool: True if roll is allowed
        """
        return game_state.can_roll()
    
    def validate_dice_toggle(self, dice_index: int, game_state: GameState) -> bool:
        """
        Validate if dice toggle is allowed.
        
        Args:
            dice_index: Index of die to toggle (0-4)
            game_state: Current game state
            
        Returns:
            bool: True if toggle is allowed
        """
        # Can only toggle after first roll and before scoring
        return (game_state.current_roll > 1 and 
                game_state.phase in ["selecting", "scoring"])
    
    def get_category_selection(self, game_state: GameState) -> Optional[str]:
        """
        Get category selection from user when in scoring phase.
        
        Args:
            game_state: Current game state
            
        Returns:
            Optional[str]: Selected category or None if cancelled
        """
        available_categories = game_state.get_available_categories()
        
        if not available_categories:
            return None
        
        print(f"\nWähle eine Kategorie (1-{len(available_categories)}) oder 'c' zum Abbrechen:")
        
        try:
            choice = self.get_single_key()
            
            if choice.lower() == 'c':
                return None
            
            # Try to parse as number
            try:
                index = int(choice) - 1
                if 0 <= index < len(available_categories):
                    return available_categories[index]
            except ValueError:
                pass
            
            return None
            
        except (EOFError, KeyboardInterrupt):
            return None
    
    def confirm_quit(self) -> bool:
        """
        Ask user to confirm quit action.
        
        Returns:
            bool: True if user confirms quit
        """
        print("\nMöchtest du das Spiel wirklich beenden? (j/n): ")
        try:
            choice = self.get_single_key().lower()
            return choice in ['j', 'y', 'q']
        except:
            return False
    
    def wait_for_any_key(self, message: str = "Drücke eine beliebige Taste...") -> None:
        """
        Wait for any key press.
        
        Args:
            message: Message to display
        """
        print(f"\n{message}")
        try:
            self.get_single_key()
        except:
            pass
    
    def get_command_help(self) -> Dict[str, str]:
        """
        Get help information for all commands.
        
        Returns:
            Dict[str, str]: Command descriptions
        """
        return {
            'SPACE': 'Würfeln',
            '1-5': 'Würfel auswählen/abwählen',
            'S': 'Spielstand anzeigen',
            'H': 'Hilfe anzeigen',
            'Q': 'Spiel beenden',
            'Ctrl+C': 'Spiel beenden',
            'ESC': 'Spiel beenden'
        }
