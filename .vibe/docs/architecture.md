# Architecture Document - CLI Kniffel App

## System Overview
Eine modulare Python-CLI-Anwendung für das klassische Kniffel-Spiel mit ASCII-Art Interface.

## Architecture Principles
- **Separation of Concerns**: Klare Trennung zwischen Game Logic, UI, und Data Management
- **Single Responsibility**: Jede Klasse hat eine klar definierte Aufgabe
- **Testability**: Lose Kopplung für einfache Unit-Tests
- **Extensibility**: Erweiterbar für zukünftige Features (Mehrspieler, Statistiken)

## Module Structure

```
kniffel/
├── main.py              # Entry point, CLI argument handling
├── game/
│   ├── __init__.py
│   ├── engine.py        # GameEngine - Hauptspiel-Logik
│   ├── state.py         # GameState - Spielzustand-Management
│   ├── rules.py         # KniffelRules - Punkteberechnung
│   └── dice.py          # DiceSet - Würfel-Management
├── ui/
│   ├── __init__.py
│   ├── renderer.py      # ASCIIRenderer - Display-Logik
│   ├── input_handler.py # InputHandler - Tastatur-Events
│   └── ascii_art.py     # ASCIIArt - Würfel und UI-Elemente
└── utils/
    ├── __init__.py
    └── validators.py    # Input-Validierung
```

## Core Components

### 1. GameEngine (game/engine.py)
**Responsibility**: Orchestriert das gesamte Spiel
- Verwaltet Spielablauf (13 Runden, 3 Würfe)
- Koordiniert zwischen UI und Game Logic
- Behandelt Spieler-Aktionen

### 2. GameState (game/state.py)
**Responsibility**: Hält den kompletten Spielzustand
- Aktuelle Runde/Wurf
- Kniffel-Block (13 Kategorien)
- Würfel-Zustand (Werte, Auswahl)
- Punktestand

### 3. KniffelRules (game/rules.py)
**Responsibility**: Implementiert alle Kniffel-Regeln
- Punkteberechnung für alle 13 Kategorien
- Bonus-System (35 Punkte bei ≥63)
- Validierung von Würfel-Kombinationen

### 4. DiceSet (game/dice.py)
**Responsibility**: Verwaltet die 5 Würfel
- Würfeln (Zufallszahlen 1-6)
- Auswahl-Status (selected/unselected)
- Würfel-Werte abrufen

### 5. ASCIIRenderer (ui/renderer.py)
**Responsibility**: Alle Display-Ausgaben
- Würfel-Darstellung mit ASCII-Art
- Kniffel-Block formatieren
- Status-Nachrichten anzeigen

### 6. InputHandler (ui/input_handler.py)
**Responsibility**: Verarbeitet Tastatur-Eingaben
- Command-Mapping (SPACE, S, 1-5, Q)
- Input-Validierung
- Event-Weiterleitung an GameEngine

## Data Flow

```
User Input → InputHandler → GameEngine → GameState
                                ↓
ASCIIRenderer ← GameEngine ← KniffelRules
     ↓
Terminal Output
```

## Key Design Decisions

1. **Command Pattern**: InputHandler mappt Tasten auf Commands
2. **State Machine**: GameEngine verwaltet Spielphasen (Rolling, Selecting, Scoring)
3. **Observer Pattern**: UI reagiert auf GameState-Änderungen
4. **Strategy Pattern**: Verschiedene Scoring-Strategien für Kategorien

## Technology Stack
- **Python 3.8+**: Hauptsprache
- **Standard Library**: Keine externen Dependencies
- **Terminal**: Cross-platform CLI-Interface
