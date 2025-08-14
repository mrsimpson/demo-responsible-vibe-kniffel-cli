"""
Game state management for Kniffel.
Tracks current round, rolls, scorecard, and game progress.
"""

from typing import Dict, List, Optional
from .dice import DiceSet
from .rules import KniffelRules


class ScoreCard:
    """Manages the Kniffel scorecard with all 13 categories."""
    
    def __init__(self):
        """Initialize empty scorecard."""
        self.scores: Dict[str, Optional[int]] = {
            category: None for category in KniffelRules.CATEGORIES
        }
        self.upper_bonus = 0
        self.total_score = 0
    
    def set_score(self, category: str, score: int) -> bool:
        """
        Set score for a category.
        
        Args:
            category: Category to score
            score: Points to assign
            
        Returns:
            bool: True if successful, False if category already filled
        """
        if category in self.scores and self.scores[category] is None:
            self.scores[category] = score
            self._recalculate_totals()
            return True
        return False
    
    def is_category_available(self, category: str) -> bool:
        """Check if category is available for scoring."""
        return category in self.scores and self.scores[category] is None
    
    def get_available_categories(self) -> List[str]:
        """Get list of categories that haven't been scored yet."""
        return [cat for cat, score in self.scores.items() if score is None]
    
    def is_complete(self) -> bool:
        """Check if all categories have been scored."""
        return all(score is not None for score in self.scores.values())
    
    def get_upper_section_total(self) -> int:
        """Get total score for upper section (before bonus)."""
        return sum(score or 0 for category, score in self.scores.items() 
                  if category in KniffelRules.UPPER_SECTION)
    
    def get_lower_section_total(self) -> int:
        """Get total score for lower section."""
        return sum(score or 0 for category, score in self.scores.items() 
                  if category in KniffelRules.LOWER_SECTION)
    
    def _recalculate_totals(self) -> None:
        """Recalculate bonus and total score."""
        rules = KniffelRules()
        upper_scores = {cat: score for cat, score in self.scores.items() 
                       if cat in KniffelRules.UPPER_SECTION and score is not None}
        self.upper_bonus = rules.calculate_upper_bonus(upper_scores)
        
        self.total_score = (self.get_upper_section_total() + 
                           self.upper_bonus + 
                           self.get_lower_section_total())


class GameState:
    """Manages the complete state of a Kniffel game."""
    
    def __init__(self):
        """Initialize new game state."""
        self.current_round = 1      # 1-13
        self.current_roll = 1       # 1-3
        self.dice = DiceSet()
        self.scorecard = ScoreCard()
        self.game_over = False
        
        # Game phase tracking
        self.phase = "rolling"      # "rolling", "selecting", "scoring"
    
    def can_roll(self) -> bool:
        """Check if player can roll dice."""
        return self.current_roll <= 3 and not self.game_over
    
    def roll_dice(self) -> bool:
        """
        Roll the dice if allowed.
        
        Returns:
            bool: True if roll was successful, False if not allowed
        """
        if self.can_roll():
            self.dice.roll()
            if self.current_roll == 1:
                self.phase = "selecting"
            self.current_roll += 1
            if self.current_roll > 3:
                self.phase = "scoring"
            return True
        return False
    
    def toggle_dice(self, dice_index: int) -> bool:
        """
        Toggle selection of a die.
        
        Args:
            dice_index: Index of die to toggle (0-4)
            
        Returns:
            bool: True if successful, False if not allowed
        """
        # Only allow dice toggle in selecting phase, not in scoring phase
        if self.phase == "selecting" and self.current_roll > 1:
            return self.dice.toggle_selection(dice_index)
        return False
    
    def score_category(self, category: str) -> bool:
        """
        Score current dice in specified category and advance to next round.
        
        Args:
            category: Category to score in
            
        Returns:
            bool: True if successful, False if category unavailable
        """
        if (self.phase == "scoring" and 
            self.scorecard.is_category_available(category)):
            
            rules = KniffelRules()
            score = rules.calculate_score(self.dice.get_values(), category)
            self.scorecard.set_score(category, score)
            
            self._next_round()
            return True
        return False
    
    def _next_round(self) -> None:
        """Advance to next round or end game."""
        if self.scorecard.is_complete():
            self.game_over = True
            self.phase = "game_over"
        else:
            self.current_round += 1
            self.current_roll = 1
            self.dice.reset_selection()
            self.phase = "rolling"
    
    def get_available_categories(self) -> List[str]:
        """Get categories available for scoring."""
        return self.scorecard.get_available_categories()
    
    def is_game_over(self) -> bool:
        """Check if game is finished."""
        return self.game_over
    
    def get_final_score(self) -> int:
        """Get final total score."""
        return self.scorecard.total_score
    
    def get_round_info(self) -> str:
        """Get formatted round information."""
        return f"Runde {self.current_round}/13, Wurf {self.current_roll}/3"
    
    def get_phase_info(self) -> str:
        """Get current game phase information."""
        if self.phase == "rolling":
            return "Drücke SPACE zum Würfeln"
        elif self.phase == "selecting":
            return "Wähle Würfel (1-5) oder drücke SPACE für nächsten Wurf"
        elif self.phase == "scoring":
            return "Wähle eine Kategorie zum Eintragen"
        elif self.phase == "game_over":
            return f"Spiel beendet! Endpunktzahl: {self.get_final_score()}"
        return ""
