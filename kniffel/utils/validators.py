"""
Input validation utilities for Kniffel game.
"""

from typing import List, Optional


class InputValidator:
    """Validates user input and game state."""
    
    @staticmethod
    def validate_dice_values(values: List[int]) -> bool:
        """
        Validate that dice values are valid.
        
        Args:
            values: List of dice values
            
        Returns:
            bool: True if all values are 1-6 and list has 5 elements
        """
        if len(values) != 5:
            return False
        
        return all(1 <= value <= 6 for value in values)
    
    @staticmethod
    def validate_dice_index(index: int) -> bool:
        """
        Validate dice index.
        
        Args:
            index: Dice index to validate
            
        Returns:
            bool: True if index is 0-4
        """
        return 0 <= index <= 4
    
    @staticmethod
    def validate_category(category: str, available_categories: List[str]) -> bool:
        """
        Validate category selection.
        
        Args:
            category: Category to validate
            available_categories: List of available categories
            
        Returns:
            bool: True if category is available
        """
        return category in available_categories
    
    @staticmethod
    def validate_round_number(round_num: int) -> bool:
        """
        Validate round number.
        
        Args:
            round_num: Round number to validate
            
        Returns:
            bool: True if round is 1-13
        """
        return 1 <= round_num <= 13
    
    @staticmethod
    def validate_roll_number(roll_num: int) -> bool:
        """
        Validate roll number.
        
        Args:
            roll_num: Roll number to validate
            
        Returns:
            bool: True if roll is 1-3
        """
        return 1 <= roll_num <= 3
    
    @staticmethod
    def sanitize_input(user_input: str) -> str:
        """
        Sanitize user input.
        
        Args:
            user_input: Raw user input
            
        Returns:
            str: Sanitized input
        """
        if not isinstance(user_input, str):
            return ""
        
        # Remove whitespace and limit length
        sanitized = user_input.strip()[:10]
        
        # Remove any potentially dangerous characters
        dangerous_chars = ['<', '>', '&', '"', "'", '\\', '/', '|']
        for char in dangerous_chars:
            sanitized = sanitized.replace(char, '')
        
        return sanitized
