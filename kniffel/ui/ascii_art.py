"""
ASCII art definitions for Kniffel game.
Contains dice faces and UI elements using Unicode characters.
"""

from typing import List


class ASCIIArt:
    """Contains all ASCII art definitions for the game."""
    
    # Dice faces using Unicode box drawing characters
    DICE_FACES = {
        1: [
            "┌─────┐",
            "│     │",
            "│  ●  │", 
            "│     │",
            "└─────┘"
        ],
        2: [
            "┌─────┐",
            "│ ●   │",
            "│     │",
            "│   ● │",
            "└─────┘"
        ],
        3: [
            "┌─────┐",
            "│ ●   │",
            "│  ●  │",
            "│   ● │",
            "└─────┘"
        ],
        4: [
            "┌─────┐",
            "│ ● ● │",
            "│     │",
            "│ ● ● │",
            "└─────┘"
        ],
        5: [
            "┌─────┐",
            "│ ● ● │",
            "│  ●  │",
            "│ ● ● │",
            "└─────┘"
        ],
        6: [
            "┌─────┐",
            "│ ● ● │",
            "│ ● ● │",
            "│ ● ● │",
            "└─────┘"
        ]
    }
    
    # Selected dice border (double lines)
    SELECTED_BORDER = [
        "╔═════╗",
        "║",
        "║",
        "║", 
        "╚═════╝"
    ]
    
    @classmethod
    def get_dice_display(cls, values: List[int], selected: List[bool]) -> List[str]:
        """
        Generate ASCII display for multiple dice.
        
        Args:
            values: List of dice values (1-6)
            selected: List of selection states
            
        Returns:
            List[str]: Lines of ASCII art for horizontal dice display
        """
        if len(values) != len(selected):
            return ["Error: values and selected lists must have same length"]
        
        dice_lines = []
        for i in range(5):  # 5 lines per die
            line = ""
            for j, (value, is_selected) in enumerate(zip(values, selected)):
                if j > 0:
                    line += " "  # Space between dice
                
                if is_selected:
                    # Use selected border
                    if i == 0:
                        line += cls.SELECTED_BORDER[0]
                    elif i == 4:
                        line += cls.SELECTED_BORDER[4]
                    else:
                        # Replace border characters with selected ones
                        dice_line = cls.DICE_FACES[value][i]
                        line += cls.SELECTED_BORDER[1] + dice_line[1:-1] + cls.SELECTED_BORDER[1]
                else:
                    line += cls.DICE_FACES[value][i]
            
            dice_lines.append(line)
        
        return dice_lines
    
    @classmethod
    def get_dice_numbers(cls, count: int, selected: List[bool]) -> str:
        """
        Generate number line under dice for selection.
        
        Args:
            count: Number of dice
            selected: Selection states
            
        Returns:
            str: Formatted number line
        """
        line = ""
        for i in range(count):
            if i > 0:
                line += " "
            
            if selected[i]:
                line += f"[  {i+1}  ]"
            else:
                line += f"   {i+1}   "
        
        return line
    
    @classmethod
    def get_scorecard_header(cls) -> List[str]:
        """Get scorecard header."""
        return [
            "╔═════════════════════════════════╗",
            "║          KNIFFEL BLOCK          ║",
            "╠═════════════════════════════════╣"
        ]
    
    @classmethod
    def get_scorecard_separator(cls) -> str:
        """Get scorecard section separator."""
        return "╠═════════════════════════════════╣"
    
    @classmethod
    def get_scorecard_footer(cls) -> str:
        """Get scorecard footer."""
        return "╚═════════════════════════════════╝"
    
    @classmethod
    def format_scorecard_line(cls, name: str, filled: bool, score: int) -> str:
        """
        Format a single scorecard line.
        
        Args:
            name: Category name
            filled: Whether category is filled
            score: Score value
            
        Returns:
            str: Formatted scorecard line
        """
        status = "✓" if filled else " "
        score_str = f"{score:3d}" if filled else "   "
        # Total width: 36 chars to match header
        # Format: ║ name(19) │ status(3) │ score(6) ║ = 1+1+19+1+1+1+3+1+1+1+6+1 = 37, remove 1 space
        name_padded = f"{name:<19}"
        return f"║ {name_padded} │ {status} │{score_str:>6} ║"
    
    @classmethod
    def get_help_text(cls) -> List[str]:
        """Get help text for commands."""
        return [
            "╔══════════════════════════════════╗",
            "║              HILFE               ║",
            "╠══════════════════════════════════╣",
            "║ SPACE  = Würfeln                 ║",
            "║ 1-5    = Würfel auswählen        ║",
            "║ S      = Spielstand anzeigen     ║",
            "║ H      = Diese Hilfe             ║",
            "║ Q      = Spiel beenden           ║",
            "╚══════════════════════════════════╝"
        ]
