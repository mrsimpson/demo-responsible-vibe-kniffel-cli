#!/usr/bin/env python3
"""
Basic tests for Kniffel game components.
"""

import sys
import os

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from kniffel.game.dice import DiceSet
from kniffel.game.rules import KniffelRules
from kniffel.game.state import GameState, ScoreCard
from kniffel.ui.ascii_art import ASCIIArt


def test_dice_set():
    """Test DiceSet functionality."""
    print("🎲 Testing DiceSet...")
    
    dice = DiceSet()
    
    # Test initial state
    assert len(dice.get_values()) == 5
    assert all(1 <= v <= 6 for v in dice.get_values())
    assert dice.get_selected_count() == 0
    
    # Test selection
    assert dice.toggle_selection(0) == True
    assert dice.is_selected(0) == True
    assert dice.get_selected_count() == 1
    
    # Test invalid index
    assert dice.toggle_selection(5) == False
    assert dice.toggle_selection(-1) == False
    
    # Test roll (should not change selected dice)
    old_value = dice.values[0]
    dice.roll()
    # Selected die should not change
    assert dice.values[0] == old_value
    
    print("✅ DiceSet tests passed!")


def test_kniffel_rules():
    """Test KniffelRules functionality."""
    print("🎯 Testing KniffelRules...")
    
    rules = KniffelRules()
    
    # Test upper section scoring
    assert rules.calculate_score([1, 1, 1, 2, 3], 'ones') == 3
    assert rules.calculate_score([2, 2, 2, 2, 3], 'twos') == 8
    
    # Test lower section scoring
    assert rules.calculate_score([3, 3, 3, 4, 5], 'three_of_kind') == 18
    assert rules.calculate_score([4, 4, 4, 4, 5], 'four_of_kind') == 21
    assert rules.calculate_score([2, 2, 3, 3, 3], 'full_house') == 25
    assert rules.calculate_score([1, 2, 3, 4, 6], 'small_straight') == 30
    assert rules.calculate_score([1, 2, 3, 4, 5], 'large_straight') == 40
    assert rules.calculate_score([6, 6, 6, 6, 6], 'kniffel') == 50
    assert rules.calculate_score([1, 2, 3, 4, 5], 'chance') == 15
    
    # Test bonus calculation
    upper_scores = {'ones': 5, 'twos': 10, 'threes': 15, 'fours': 20, 'fives': 25, 'sixes': 0}
    assert rules.calculate_upper_bonus(upper_scores) == 35  # 75 >= 63
    
    upper_scores_low = {'ones': 3, 'twos': 6, 'threes': 9, 'fours': 12, 'fives': 15, 'sixes': 0}
    assert rules.calculate_upper_bonus(upper_scores_low) == 0  # 45 < 63
    
    print("✅ KniffelRules tests passed!")


def test_game_state():
    """Test GameState functionality."""
    print("🎮 Testing GameState...")
    
    state = GameState()
    
    # Test initial state
    assert state.current_round == 1
    assert state.current_roll == 1
    assert state.phase == "rolling"
    assert not state.is_game_over()
    
    # Test rolling
    assert state.can_roll() == True
    assert state.roll_dice() == True
    assert state.current_roll == 2
    assert state.phase == "selecting"
    
    # Test dice selection
    assert state.toggle_dice(0) == True
    
    # Test scoring
    state.current_roll = 4  # Force to scoring phase
    state.phase = "scoring"
    available = state.get_available_categories()
    assert len(available) == 13
    
    # Score a category
    assert state.score_category('ones') == True
    assert state.current_round == 2
    assert len(state.get_available_categories()) == 12
    
    print("✅ GameState tests passed!")


def test_ascii_art():
    """Test ASCII art generation."""
    print("🎨 Testing ASCII Art...")
    
    # Test dice display
    dice_lines = ASCIIArt.get_dice_display([1, 2, 3, 4, 5], [False, True, False, True, False])
    assert len(dice_lines) == 5  # 5 lines per dice row
    assert len(dice_lines[0]) > 0  # Should have content
    
    # Test numbers line
    numbers = ASCIIArt.get_dice_numbers(5, [False, True, False, True, False])
    assert "1" in numbers and "5" in numbers
    
    # Test scorecard elements
    header = ASCIIArt.get_scorecard_header()
    assert len(header) > 0
    
    line = ASCIIArt.format_scorecard_line("Test", True, 25)
    assert "Test" in line and "25" in line
    
    print("✅ ASCII Art tests passed!")


def run_all_tests():
    """Run all tests."""
    print("🧪 Running Kniffel Tests...")
    print("=" * 50)
    
    try:
        test_dice_set()
        test_kniffel_rules()
        test_game_state()
        test_ascii_art()
        
        print("=" * 50)
        print("🎉 All tests passed! The game should work correctly.")
        print("Run 'python run_kniffel.py' to start the game.")
        
    except AssertionError as e:
        print(f"❌ Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Unexpected error during testing: {e}")
        sys.exit(1)


if __name__ == "__main__":
    run_all_tests()
