# Requirements Document - CLI Kniffel App

## REQ-1: Kniffel Gameplay
**User Story:** Als Spieler möchte ich eine vollständige Kniffel-Partie spielen können, damit ich das klassische Würfelspiel digital genießen kann.

**Acceptance Criteria:**
- WHEN Spiel gestartet wird THEN das System SHALL 13 Runden mit je max. 3 Würfen bereitstellen
- WHEN Spieler würfelt THEN das System SHALL 5 zufällige Würfel (1-6) generieren
- WHEN Spieler Würfel auswählt THEN das System SHALL diese für nächsten Wurf beibehalten
- WHEN alle 13 Kategorien gefüllt sind THEN das System SHALL Endpunktzahl berechnen und anzeigen

## REQ-2: ASCII Interface
**User Story:** Als Spieler möchte ich eine intuitive ASCII-Benutzeroberfläche haben, damit ich das Spiel einfach bedienen kann.

**Acceptance Criteria:**
- WHEN Würfel angezeigt werden THEN das System SHALL ASCII-Art Würfel-Darstellung verwenden
- WHEN Spieler Taste drückt THEN das System SHALL entsprechende Aktion ausführen (SPACE=Würfeln, S=Score, 1-5=Toggle)
- WHEN Würfel ausgewählt ist THEN das System SHALL diesen visuell markieren (eckige Klammern)
- WHEN ungültige Eingabe erfolgt THEN das System SHALL Fehlermeldung anzeigen

## REQ-3: Punkteberechnung
**User Story:** Als Spieler möchte ich korrekte Punkteberechnung nach deutschen Kniffel-Regeln, damit das Spiel fair und regelkonform ist.

**Acceptance Criteria:**
- WHEN obere Hälfte ≥63 Punkte hat THEN das System SHALL 35 Bonus-Punkte hinzufügen
- WHEN Kategorie gewählt wird THEN das System SHALL korrekte Punkte für Würfel-Kombination berechnen
- WHEN alle Kategorien gefüllt sind THEN das System SHALL Gesamtpunktzahl korrekt summieren
- WHEN Kniffel gewürfelt wird THEN das System SHALL 50 Punkte vergeben

## REQ-4: Spielzustand-Management
**User Story:** Als Spieler möchte ich jederzeit den aktuellen Spielstand einsehen können, damit ich strategische Entscheidungen treffen kann.

**Acceptance Criteria:**
- WHEN 'S' gedrückt wird THEN das System SHALL vollständigen Kniffel-Block anzeigen
- WHEN Runde läuft THEN das System SHALL aktuelle Runde und Wurf-Nummer anzeigen
- WHEN Kategorie bereits gefüllt ist THEN das System SHALL diese als nicht verfügbar markieren
- WHEN Spiel beendet ist THEN das System SHALL Endpunktzahl und Ranking anzeigen

## REQ-5: Fehlerbehandlung
**User Story:** Als Spieler möchte ich klare Fehlermeldungen erhalten, damit ich verstehe was schief gelaufen ist.

**Acceptance Criteria:**
- IF ungültige Taste gedrückt wird THEN das System SHALL "Ungültige Eingabe" Meldung anzeigen
- IF bereits 3 Würfe verwendet wurden THEN das System SHALL "Kategorie wählen" Meldung anzeigen
- IF Kategorie bereits belegt ist THEN das System SHALL "Kategorie bereits gewählt" Meldung anzeigen
- IF Spiel beendet ist THEN das System SHALL weitere Eingaben ignorieren
