"""
Dice management for Kniffel game.
Handles rolling, selection, and state of the 5 dice.
"""

import random
from typing import List


class DiceSet:
    """Manages the 5 dice used in Kniffel game."""
    
    def __init__(self):
        """Initialize dice set with default values."""
        self.values = [1, 1, 1, 1, 1]  # Current dice values (1-6)
        self.selected = [False] * 5    # Selection status for each die
    
    def roll(self) -> None:
        """Roll all unselected dice with random values 1-6."""
        for i in range(5):
            if not self.selected[i]:
                self.values[i] = random.randint(1, 6)
    
    def toggle_selection(self, index: int) -> bool:
        """
        Toggle selection status of a die.
        
        Args:
            index: Die index (0-4)
            
        Returns:
            bool: True if toggle was successful, False if invalid index
        """
        if 0 <= index <= 4:
            self.selected[index] = not self.selected[index]
            return True
        return False
    
    def get_values(self) -> List[int]:
        """Get current values of all dice."""
        return self.values.copy()
    
    def get_selected_indices(self) -> List[int]:
        """Get indices of currently selected dice."""
        return [i for i, selected in enumerate(self.selected) if selected]
    
    def reset_selection(self) -> None:
        """Reset all dice to unselected state."""
        self.selected = [False] * 5
    
    def is_selected(self, index: int) -> bool:
        """Check if a specific die is selected."""
        if 0 <= index <= 4:
            return self.selected[index]
        return False
    
    def get_selected_count(self) -> int:
        """Get number of currently selected dice."""
        return sum(self.selected)
