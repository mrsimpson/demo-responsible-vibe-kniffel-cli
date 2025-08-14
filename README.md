# 🎲 Kniffel CLI - Das klassische Würfelspiel

Eine vollständige Implementierung des klassischen Kniffel-Spiels als Command Line Interface mit ASCII-Art.

## ✨ Features

- **Klassisches Kniffel** nach deutschen Regeln (13 Kategorien)
- **ASCII-Art Würfel** mit Unicode-Zeichen für professionelle Darstellung
- **Intuitive Steuerung** mit Einzeltasten-Eingabe
- **Vollständiger Spielablauf** mit 13 Runden und je 3 Würfen
- **Automatische Punkteberechnung** inklusive Bonus-System
- **Interaktiver Spielstand** mit formatiertem Kniffel-Block

## 🚀 Installation & Start

### Voraussetzungen
- Python 3.8 oder höher
- Unix-ähnliches System (Linux, macOS) für optimale Erfahrung

### Spiel starten
```bash
python run_kniffel.py
```

oder – wenn Python als Executor im System ist – ganz einfach

```bash
./run_kniffel.py
```

### Tests ausführen
```bash
python test_kniffel.py
```

## 🎮 Spielsteuerung

| Taste | Aktion |
|-------|--------|
| `SPACE` | Würfeln |
| `1-5` | Würfel auswählen/abwählen |
| `S` | Spielstand anzeigen |
| `H` | Hilfe anzeigen |
| `Q` | Spiel beenden |
| `Ctrl+C` | Spiel beenden |

## 📋 Spielregeln

### Spielablauf
1. **13 Runden** mit je maximal **3 Würfen**
2. Nach jedem Wurf können Würfel zum Behalten ausgewählt werden
3. Nach dem letzten Wurf muss eine Kategorie zum Eintragen gewählt werden
4. Jede Kategorie kann nur einmal verwendet werden

### Kategorien

#### Obere Hälfte
- **Einser bis Sechser**: Summe aller entsprechenden Würfel
- **Bonus**: 35 Punkte bei ≥63 Punkten in der oberen Hälfte

#### Untere Hälfte
- **Dreierpasch**: Summe aller Würfel (bei mind. 3 gleichen)
- **Viererpasch**: Summe aller Würfel (bei mind. 4 gleichen)
- **Full House**: 25 Punkte (3 gleiche + 2 gleiche)
- **Kleine Straße**: 30 Punkte (4 aufeinanderfolgende Zahlen)
- **Große Straße**: 40 Punkte (5 aufeinanderfolgende Zahlen)
- **Kniffel**: 50 Punkte (5 gleiche Würfel)
- **Chance**: Summe aller Würfel

## 🏗️ Architektur

Das Spiel ist modular aufgebaut:

```
kniffel/
├── game/           # Spiellogik
│   ├── engine.py   # Hauptspiel-Engine
│   ├── state.py    # Spielzustand-Management
│   ├── rules.py    # Kniffel-Regeln und Punkteberechnung
│   └── dice.py     # Würfel-Management
├── ui/             # Benutzeroberfläche
│   ├── renderer.py # ASCII-Rendering
│   ├── input_handler.py # Eingabe-Verarbeitung
│   └── ascii_art.py # ASCII-Art Definitionen
└── utils/          # Hilfsfunktionen
    └── validators.py # Input-Validierung
```

## 🎯 Beispiel-Spielverlauf

```
🎲 KNIFFEL 🎲
==================================================
Runde 1/13, Wurf 1/3

Würfel (1-5 zum Auswählen, SPACE zum Würfeln):
┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐
│ ● ● │ │  ●  │ │ ● ● │ │ ●●● │ │  ●  │
│     │ │  ●  │ │  ●  │ │     │ │ ● ● │
│ ● ● │ │  ●  │ │ ● ● │ │ ●●● │ │  ●  │
└─────┘ └─────┘ └─────┘ └─────┘ └─────┘
   1       2    [  4  ]    6       5
                (ausgewählt)

Wähle Würfel (1-5) oder drücke SPACE für nächsten Wurf

Befehle: S=Score | H=Hilfe | Q=Beenden
==================================================
```

## 🧪 Tests

Das Projekt enthält umfassende Tests für alle Komponenten:
- DiceSet-Funktionalität
- Kniffel-Regeln und Punkteberechnung
- Spielzustand-Management
- ASCII-Art Generierung

## 🔧 Technische Details

- **Sprache**: Python 3.8+
- **Dependencies**: Nur Python Standard Library
- **Plattform**: Optimiert für Unix-Systeme (Linux, macOS)
- **Input**: Raw terminal input für Einzeltasten-Steuerung
- **Display**: Unicode-basierte ASCII-Art

## 📝 Lizenz

Dieses Projekt wurde als Lernprojekt entwickelt und steht unter der MIT-Lizenz.

## 🎉 Viel Spaß beim Spielen!

Entwickelt mit ❤️ und Python für alle Kniffel-Fans!
