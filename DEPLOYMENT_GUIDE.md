# 🚀 Kniffel CLI - Deployment Guide

## 📋 Systemanforderungen

### Minimum Requirements
- **Python**: 3.8 oder höher
- **RAM**: 10 MB verfügbarer Speicher
- **Festplatte**: 1 MB freier Speicherplatz
- **Terminal**: Textbasiertes Terminal mit Unicode-Unterstützung

### Empfohlene Umgebung
- **Betriebssystem**: Linux, macOS (Unix-ähnlich)
- **Terminal**: Moderne Terminal-Emulatoren mit Unicode-Support
- **Python**: 3.9+ für optimale Performance

### Windows-Unterstützung
- **Funktional**: Ja, mit Fallback-Mechanismen
- **Einschränkungen**: Einzeltasten-Eingabe verwendet Fallback-Modus
- **Empfehlung**: Windows Terminal oder PowerShell für beste Erfahrung

## 📦 Installation

### Schnellstart
```bash
# 1. Repository klonen oder Dateien kopieren
git clone <repository-url>
cd kniffel-cli

# 2. Python-Version prüfen
python --version  # Sollte 3.8+ sein

# 3. Spiel starten
python run_kniffel.py
```

### Manuelle Installation
```bash
# 1. Projektstruktur erstellen
mkdir kniffel-cli
cd kniffel-cli

# 2. Alle Python-Dateien kopieren
# (Siehe Dateiliste unten)

# 3. Ausführungsrechte setzen (Unix)
chmod +x run_kniffel.py

# 4. Tests ausführen (optional)
python test_kniffel.py
```

## 📁 Dateistruktur

### Erforderliche Dateien
```
kniffel-cli/
├── run_kniffel.py              # Hauptstarter
├── test_kniffel.py             # Basis-Tests
├── comprehensive_test_plan.py  # Umfassende Tests
├── kniffel/
│   ├── __init__.py
│   ├── main.py                 # Entry Point
│   ├── game/
│   │   ├── __init__.py
│   │   ├── engine.py           # Spiel-Engine
│   │   ├── state.py            # Spielzustand
│   │   ├── rules.py            # Kniffel-Regeln
│   │   └── dice.py             # Würfel-Management
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── renderer.py         # ASCII-Rendering
│   │   ├── input_handler.py    # Eingabe-Verarbeitung
│   │   └── ascii_art.py        # ASCII-Art
│   └── utils/
│       ├── __init__.py
│       └── validators.py       # Input-Validierung
├── README.md                   # Benutzer-Dokumentation
└── PROJECT_SUMMARY.md          # Projekt-Übersicht
```

## 🔧 Konfiguration

### Keine Konfiguration erforderlich
Das Spiel läuft out-of-the-box ohne zusätzliche Konfiguration.

### Optionale Anpassungen
```python
# In kniffel/ui/ascii_art.py können ASCII-Zeichen angepasst werden
# Beispiel: Andere Würfel-Symbole verwenden
DICE_FACES = {
    1: ["┌─────┐", "│     │", "│  ●  │", "│     │", "└─────┘"],
    # ... weitere Anpassungen
}
```

## 🧪 Verifikation

### Basis-Tests
```bash
# Grundfunktionalität testen
python test_kniffel.py

# Erwartete Ausgabe:
# 🧪 Running Kniffel Tests...
# ✅ DiceSet tests passed!
# ✅ KniffelRules tests passed!
# ✅ GameState tests passed!
# ✅ ASCII Art tests passed!
# 🎉 All tests passed!
```

### Umfassende Tests
```bash
# Vollständige Test-Suite
python comprehensive_test_plan.py

# Erwartete Ausgabe:
# 🚀 Starting Comprehensive Test Suite...
# ✅ Edge Cases - Dice PASSED
# ✅ Edge Cases - Scoring PASSED
# ... (8 weitere Tests)
# 🎉 All comprehensive tests passed!
```

### Manueller Test
```bash
# Spiel starten und kurz testen
python run_kniffel.py

# Erwartete Ausgabe:
# 🎲 Kniffel - Das klassische Würfelspiel 🎲
# Willkommen bei Kniffel! 🎲
# [Drücke Enter zum Fortfahren...]
```

## 🚀 Produktive Nutzung

### Spiel starten
```bash
python run_kniffel.py
```

### Spielsteuerung
- **SPACE**: Würfeln
- **1-5**: Würfel auswählen/abwählen
- **1-13 + Enter**: Kategorie wählen (in Scoring-Phase)
- **S**: Spielstand anzeigen
- **H**: Hilfe anzeigen
- **Q**: Spiel beenden
- **Ctrl+C**: Notfall-Beendigung

## 🔍 Troubleshooting

### Häufige Probleme

#### "Python nicht gefunden"
```bash
# Lösung: Python-Installation prüfen
python3 --version
# oder
python --version

# Falls nicht installiert: Python von python.org herunterladen
```

#### "Module nicht gefunden"
```bash
# Lösung: Sicherstellen, dass alle Dateien vorhanden sind
ls -la kniffel/
ls -la kniffel/game/
ls -la kniffel/ui/
ls -la kniffel/utils/

# __init__.py Dateien prüfen
find . -name "__init__.py"
```

#### "Unicode-Zeichen werden nicht angezeigt"
```bash
# Lösung: Terminal-Encoding prüfen
echo $LANG
# Sollte UTF-8 enthalten (z.B. en_US.UTF-8)

# Alternative: Moderneren Terminal verwenden
# - Linux: GNOME Terminal, Konsole
# - macOS: Terminal.app, iTerm2
# - Windows: Windows Terminal, PowerShell
```

#### "Einzeltasten-Eingabe funktioniert nicht"
- **Windows**: Normal - Fallback-Modus wird automatisch verwendet
- **Unix**: Terminal-Rechte prüfen, moderneren Terminal verwenden

### Debug-Modus
```bash
# Detaillierte Fehlerausgabe
python -u run_kniffel.py

# Mit Traceback bei Fehlern
python -X dev run_kniffel.py
```

## 📊 Performance-Optimierung

### Für bessere Performance
- **Python 3.9+** verwenden
- **Modernen Terminal** mit Hardware-Beschleunigung
- **Ausreichend RAM** (mindestens 10MB frei)

### Speicher-Optimierung
Das Spiel ist bereits speicher-optimiert:
- < 10MB RAM-Verbrauch
- Keine Memory Leaks
- Effiziente Datenstrukturen

## 🔒 Sicherheit

### Sicherheits-Features
- ✅ **Keine Netzwerk-Verbindungen**
- ✅ **Keine Dateisystem-Zugriffe** (außer Code-Ausführung)
- ✅ **Input-Sanitization** für alle Benutzereingaben
- ✅ **Keine externen Dependencies**

### Sicherheits-Empfehlungen
- Spiel nur aus vertrauenswürdigen Quellen ausführen
- Python-Installation aktuell halten
- Bei Problemen: Spiel mit `Ctrl+C` beenden

## 📞 Support

### Bei Problemen
1. **Tests ausführen**: `python test_kniffel.py`
2. **Python-Version prüfen**: `python --version`
3. **Terminal-Kompatibilität testen**: Unicode-Zeichen anzeigen
4. **Dokumentation lesen**: README.md und PROJECT_SUMMARY.md

### Bekannte Einschränkungen
- **Windows**: Einzeltasten-Eingabe verwendet Fallback
- **Alte Terminals**: Möglicherweise eingeschränkte Unicode-Unterstützung
- **Python < 3.8**: Nicht unterstützt

## 🎉 Viel Spaß beim Spielen!

Das Kniffel CLI-Spiel ist bereit für den produktiven Einsatz. Alle Tests bestanden, alle Features implementiert, alle Bugs behoben.

**Entwickelt mit ❤️ und Python für alle Kniffel-Fans!** 🎲
