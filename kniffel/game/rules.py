"""
Kniffel rules and scoring logic.
Implements all 13 categories and bonus calculations according to German Kniffel rules.
"""

from typing import List, Dict
from collections import Counter


class KniffelRules:
    """Implements Kniffel scoring rules and validations."""
    
    # All 13 categories in German Kniffel
    CATEGORIES = [
        'ones', 'twos', 'threes', 'fours', 'fives', 'sixes',  # Upper section
        'three_of_kind', 'four_of_kind', 'full_house', 
        'small_straight', 'large_straight', 'kniffel', 'chance'  # Lower section
    ]
    
    # German category names for display
    CATEGORY_NAMES = {
        'ones': 'Einser', 'twos': 'Zweier', 'threes': 'Dreier',
        'fours': 'Vierer', 'fives': 'Fünfer', 'sixes': 'Sechser',
        'three_of_kind': 'Dreierpasch', 'four_of_kind': 'Viererpasch',
        'full_house': 'Full House', 'small_straight': 'Kleine Straße',
        'large_straight': 'Große Straße', 'kniffel': 'Kniffel', 'chance': 'Chance'
    }
    
    UPPER_SECTION = ['ones', 'twos', 'threes', 'fours', 'fives', 'sixes']
    LOWER_SECTION = ['three_of_kind', 'four_of_kind', 'full_house', 
                     'small_straight', 'large_straight', 'kniffel', 'chance']
    
    def calculate_score(self, dice_values: List[int], category: str) -> int:
        """
        Calculate score for given dice values in specified category.
        
        Args:
            dice_values: List of 5 dice values (1-6)
            category: Category to score in
            
        Returns:
            int: Points scored (0 if combination doesn't match category)
        """
        if len(dice_values) != 5:
            return 0
            
        counts = Counter(dice_values)
        sorted_values = sorted(dice_values)
        
        # Upper section - count matching numbers
        if category == 'ones':
            return dice_values.count(1) * 1
        elif category == 'twos':
            return dice_values.count(2) * 2
        elif category == 'threes':
            return dice_values.count(3) * 3
        elif category == 'fours':
            return dice_values.count(4) * 4
        elif category == 'fives':
            return dice_values.count(5) * 5
        elif category == 'sixes':
            return dice_values.count(6) * 6
            
        # Lower section
        elif category == 'three_of_kind':
            if max(counts.values()) >= 3:
                return sum(dice_values)
            return 0
            
        elif category == 'four_of_kind':
            if max(counts.values()) >= 4:
                return sum(dice_values)
            return 0
            
        elif category == 'full_house':
            count_values = sorted(counts.values())
            if count_values == [2, 3]:
                return 25
            return 0
            
        elif category == 'small_straight':
            # 4 consecutive numbers
            if self._has_straight(sorted_values, 4):
                return 30
            return 0
            
        elif category == 'large_straight':
            # 5 consecutive numbers
            if self._has_straight(sorted_values, 5):
                return 40
            return 0
            
        elif category == 'kniffel':
            if max(counts.values()) == 5:
                return 50
            return 0
            
        elif category == 'chance':
            return sum(dice_values)
            
        return 0
    
    def _has_straight(self, sorted_values: List[int], length: int) -> bool:
        """Check if dice contain a straight of given length."""
        unique_values = list(set(sorted_values))
        unique_values.sort()
        
        if len(unique_values) < length:
            return False
            
        # Check for consecutive sequence
        for i in range(len(unique_values) - length + 1):
            consecutive = True
            for j in range(length - 1):
                if unique_values[i + j + 1] != unique_values[i + j] + 1:
                    consecutive = False
                    break
            if consecutive:
                return True
        return False
    
    def calculate_upper_bonus(self, upper_scores: Dict[str, int]) -> int:
        """
        Calculate bonus for upper section (35 points if sum >= 63).
        
        Args:
            upper_scores: Dictionary with scores for upper section categories
            
        Returns:
            int: Bonus points (35 or 0)
        """
        total = sum(score for category, score in upper_scores.items() 
                   if category in self.UPPER_SECTION and score is not None)
        return 35 if total >= 63 else 0
    
    def is_valid_combination(self, dice_values: List[int], category: str) -> bool:
        """
        Check if dice values form a valid combination for the category.
        Note: In Kniffel, any dice can be scored in any category (might score 0).
        
        Args:
            dice_values: List of 5 dice values
            category: Category to check
            
        Returns:
            bool: Always True (any combination can be scored anywhere)
        """
        return category in self.CATEGORIES and len(dice_values) == 5
    
    def get_category_name(self, category: str) -> str:
        """Get German display name for category."""
        return self.CATEGORY_NAMES.get(category, category)
