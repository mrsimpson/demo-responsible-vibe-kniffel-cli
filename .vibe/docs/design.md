# Design Document - CLI Kniffel App

## Class Design

### GameEngine Class
```python
class GameEngine:
    def __init__(self):
        self.state = GameState()
        self.rules = KniffelRules()
        self.renderer = ASCIIRenderer()
        self.input_handler = InputHandler()
    
    def start_game(self) -> None
    def process_input(self, key: str) -> bool  # Returns False to quit
    def roll_dice(self) -> None
    def toggle_dice(self, dice_index: int) -> None
    def show_score(self) -> None
    def select_category(self, category: str) -> None
    def is_game_over(self) -> bool
```

### GameState Class
```python
class GameState:
    def __init__(self):
        self.current_round = 1  # 1-13
        self.current_roll = 1   # 1-3
        self.dice = DiceSet()
        self.scorecard = ScoreCard()
        self.total_score = 0
    
    def next_round(self) -> None
    def reset_roll_count(self) -> None
    def can_roll(self) -> bool
    def get_available_categories(self) -> List[str]
```

### DiceSet Class
```python
class DiceSet:
    def __init__(self):
        self.values = [1, 1, 1, 1, 1]  # Current dice values
        self.selected = [False] * 5    # Selection status
    
    def roll(self) -> None  # Roll unselected dice
    def toggle_selection(self, index: int) -> None
    def get_values(self) -> List[int]
    def get_selected_indices(self) -> List[int]
    def reset_selection(self) -> None
```

### KniffelRules Class
```python
class KniffelRules:
    CATEGORIES = [
        'ones', 'twos', 'threes', 'fours', 'fives', 'sixes',
        'three_of_kind', 'four_of_kind', 'full_house', 
        'small_straight', 'large_straight', 'kniffel', 'chance'
    ]
    
    def calculate_score(self, dice_values: List[int], category: str) -> int
    def calculate_upper_bonus(self, upper_scores: Dict[str, int]) -> int
    def is_valid_combination(self, dice_values: List[int], category: str) -> bool
```

### ASCIIRenderer Class
```python
class ASCIIRenderer:
    def render_dice(self, dice_set: DiceSet) -> str
    def render_scorecard(self, scorecard: ScoreCard) -> str
    def render_game_status(self, state: GameState) -> str
    def render_help(self) -> str
    def clear_screen(self) -> None
    def show_message(self, message: str) -> None
```

### InputHandler Class
```python
class InputHandler:
    COMMANDS = {
        ' ': 'roll',
        's': 'show_score', 
        'q': 'quit',
        'h': 'help',
        '1': 'toggle_dice_1',
        '2': 'toggle_dice_2',
        '3': 'toggle_dice_3',
        '4': 'toggle_dice_4',
        '5': 'toggle_dice_5'
    }
    
    def get_input(self) -> str
    def parse_command(self, key: str) -> Optional[str]
    def validate_input(self, key: str, game_state: GameState) -> bool
```

## ASCII Art Design

### Dice Representation
```python
DICE_FACES = {
    1: ["┌─────┐", "│     │", "│  ●  │", "│     │", "└─────┘"],
    2: ["┌─────┐", "│ ●   │", "│     │", "│   ● │", "└─────┘"],
    3: ["┌─────┐", "│ ●   │", "│  ●  │", "│   ● │", "└─────┘"],
    4: ["┌─────┐", "│ ● ● │", "│     │", "│ ● ● │", "└─────┘"],
    5: ["┌─────┐", "│ ● ● │", "│  ●  │", "│ ● ● │", "└─────┘"],
    6: ["┌─────┐", "│ ● ● │", "│ ● ● │", "│ ● ● │", "└─────┘"]
}

SELECTED_BORDER = ["╔═════╗", "║", "║", "║", "╚═════╝"]
```

### Score Card Layout
```
╔══════════════════════════════════╗
║           KNIFFEL BLOCK          ║
╠══════════════════════════════════╣
║ Einser    │     │ 3 × 1 =    3   ║
║ Zweier    │     │ 2 × 2 =    4   ║
║ Dreier    │  ✓  │ 4 × 3 =   12   ║
║ ...       │     │               ║
╠══════════════════════════════════╣
║ Summe Oben:              19      ║
║ Bonus (≥63):              0      ║
╠══════════════════════════════════╣
║ Dreierpasch │     │         0    ║
║ ...         │     │              ║
╠══════════════════════════════════╣
║ GESAMT:                  19      ║
╚══════════════════════════════════╝
```

## Game Flow State Machine

```
START → ROLLING → SELECTING → SCORING → NEXT_ROUND
  ↑                                         ↓
  └─────────── GAME_OVER ←─────────────────┘
```

### State Transitions
- **ROLLING**: Player can press SPACE to roll dice
- **SELECTING**: Player can select/deselect dice (1-5 keys)
- **SCORING**: Player must choose category after 3 rolls
- **NEXT_ROUND**: Advance to next round, reset dice selection
- **GAME_OVER**: All 13 categories filled, show final score

## Error Handling Strategy

### Input Validation
```python
def validate_dice_toggle(dice_index: int, game_state: GameState) -> bool:
    if game_state.current_roll == 1:
        return False  # Can't select before first roll
    if dice_index < 0 or dice_index > 4:
        return False  # Invalid dice index
    return True

def validate_roll_action(game_state: GameState) -> bool:
    if game_state.current_roll > 3:
        return False  # Already used all 3 rolls
    return True
```

### Error Messages
- "Ungültige Eingabe! Drücke 'h' für Hilfe"
- "Du musst erst würfeln!"
- "Alle 3 Würfe verwendet - wähle eine Kategorie"
- "Kategorie bereits belegt!"

## Performance Considerations
- **Memory**: Minimal state storage, no persistent data
- **Rendering**: Only redraw changed parts of screen
- **Input**: Non-blocking input handling for responsive UI

## Testing Strategy
- **Unit Tests**: Jede Klasse isoliert testbar
- **Integration Tests**: GameEngine mit Mock-UI
- **Manual Tests**: Vollständige Spielabläufe

## Future Extensions
- **Multiplayer**: Erweitere GameState für mehrere Spieler
- **Statistics**: Persistente Speicherung von Spielergebnissen
- **AI Opponent**: Strategische KI-Gegner
- **Themes**: Verschiedene ASCII-Art Styles
