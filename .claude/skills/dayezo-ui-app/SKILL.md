---
name: dayezo-ui-app
description: Gestaltet oder überarbeitet eine App im DAYEZO-Design-System (Dachmarke „DAYEZO – Dein Alltag. Einfach gelöst.“): UI, Mockups, Einstieg, App-Icon, Farbe. Nutzen bei jeder neuen oder bestehenden PACI1/DAYEZO-App.
---

# DAYEZO UI-App

DAYEZO («Your **day**, **e**a**z**y and **o**rganized») ist die Dachmarke einer App-Familie, früher SIMPX. Jede App fühlt sich „wie aus einem Guss“ an: gleiche Karten, gleicher Abhak-Kreis, gleiche Tab-Leiste, eigene Farbe und eigene kleine Bildwelt.
Claim DE: **DAYEZO – Dein Alltag. Einfach gelöst.** · International: **DAYEZO – Your day. Easy and organized.** · FR: **Ton quotidien. Tout simplement.** · IT: **La tua giornata. Più semplice.**

**Name als Präfix:** DAYEZO Garten, DAYEZO Meds, DAYEZO Ferien, DAYEZO TV-Replay, DAYEZO Ausschnitte, DAYEZO Neu im Stream, DAYEZO Streaming-CH. Der volle Name steht unter «Mehr», im Manifest (`name`) und auf der Webseite. Unter dem Icon (`short_name`) und klein über der Begrüssung bleibt der kurze App-Name. Immer DAYEZO in Grossbuchstaben, nie SIMPX.

## Ablauf für eine neue oder bestehende App

1. **App verstehen:** Bestehende App öffnen (Text lesen, Screenshots), Kernaufgabe, Ersteingabe und täglichen Betrieb notieren.
2. **Farbe wählen:** eine freie Farbe aus der Tabelle unten. Alltags-Apps starten hell, Abend- und Medien-Apps (Streaming, TV) starten dunkel.
3. **Einstieg planen** nach dem Muster unten (Pflicht nur das Minimum, alles andere später als Karten).
4. **Screens bauen:** Willkommen, 1–2 Einrichtungs-Schritte, Haupt-Tab mit Kopfkarte und Karten, Erfolgsmoment, Dark-Variante.
5. **App-Icon zeichnen** nach dem Icon-Rezept.
6. **Prüfen** mit der Checkliste am Ende, dann Poster rendern (3 Phones schräg auf Verlauf in App-Tönen, Marke und Claim unten links).

## App-Farben

Die volle App-Farbe kommt **nur** vor bei: aktivem Tab, „+“-Button, fälligen Aufgaben (Ring und Statuszeile). Illustrationen nutzen nur weiche Pastelltöne der Farbe.

| App | Farbe | Status |
|---|---|---|
| Gartenbewässerung | #2E8B57 Grün | vergeben |
| Meine Medikamente | #D97724 Amber | vergeben |
| Ferienplaner | #00809D Blau/Petrol | vergeben |
| Streaming-CH | #D62839 Rot | vergeben |
| Neu im Stream | #9B3FD1 Violett | vergeben |
| TV-Replay | #3F5BD9 Indigo | vergeben |
| (neu) | #1E7FD8 Himmelblau | frei |
| (neu) | #0E9384 Türkis | frei |
| (neu) | #5E8A1E Moos | frei |
| Ausschnitte (Artikel) | #B07A08 Senf für Ringe, dunkler #8A5F00 für Text; Flächen (Plus, Tab-Pill) leuchtend gelb #FFCB1F mit schwarzem Symbol | vergeben |
| (neu) | #C2185B Himbeere | frei |
| (neu) | #4F6A78 Schiefer | frei |

Alle Farben haben mindestens 3:1 Kontrast zu Weiss und zu #121315. Eine vergebene Farbe nie doppelt nutzen. Wenn eine Reservefarbe vergeben wird: Tabelle hier aktualisieren. Sind alle vergeben, eine neue Farbe mit ≥ 30° Farbton-Abstand zu allen bestehenden wählen und den Kontrast prüfen.

## Grundlagen (Tokens)

| Token | Hell | Dunkel |
|---|---|---|
| Hintergrund | #F7F8FA | #121315 |
| Karte | #FFFFFF | #1C1E21 |
| Text | #16181D | #F2F3F5 |
| Text gedämpft | #6B7280 | #9AA0A8 |
| Linie | #E8EAEE | #2A2D31 |
| Kreis offen | #CDD2D9 | #474C53 |
| Erledigt | #A3AAB3 | #5C626A |
| Schatten Karte | 0 1 2 / 4 % + 0 4 14 / 6 % | 0 1 2 / 35 % + 0 4 14 / 30 % |

- Radien: Karte 16 px, Kachel 14 px, Kopfkarte 24 px, Knöpfe 18 px, „+“ 22 px.
- Schrift: **Fredoka 600** für Titel und Abschnitte, **Nunito 600/800** für Text. Emoji über Systemschrift (Noto Color Emoji als Fallback).
- Raster: Seitenrand 16 px, 8-px-Raster. Seitentitel 28 px, Abschnitt 17 px, Kartentitel 16.5 px/800, Statuszeile 14 px/600.
- Fertiges CSS liegt in `assets/dayezo-tokens.css` (Klassen `sx-card`, `sx-check`, `sx-tabbar`, `sx-fab`, `sx-primary` usw.; App über `data-app="…"`, Modus über `data-theme="dark"`). Fehlt die Datei, die Werte oben direkt verwenden.

## Komponenten

- **Karte (Kern):** links quadratische Kachel 52×52 (Emoji auf Pastellfläche, Foto oder Plakat-Ausschnitt), Mitte Titel + genau 1 Statuszeile, rechts **Abhak-Kreis 44×44** für Einhand-Bedienung.
  - Offen: grauer Ring. **Fällig:** Ring 3 px in App-Farbe + heller Halo, Statuszeile in App-Farbe 800. **Erledigt:** grau gefüllt mit weissem Häkchen, Titel durchgestrichen, Kachel entsättigt.
- **Kopfkarte (Hero):** 196 px hoch, Radius 24, flache Illustration der App-Welt unten, oben ein Satz mit Stimmung („Heute ist Giesstag 💧“, „Noch 23 Tage 🏖️“) + eine Zeile Fakten, rechts optional Fortschrittsring (z. B. 1/4). Medien-Apps: grosses Plakat oder laufende Sendung mit Fortschrittsbalken.
- **Startbildschirm (Kopf, immer in dieser Reihenfolge):** 1. App-Name klein (Nunito 15 px/700, Text gedämpft). 2. Begrüssung als Seitentitel (Fredoka 28) mit dem festen Emoji der App, z. B. „Guten Morgen, Pascal 💊“; rechts auf gleicher Höhe der Chip „Hilfe“. 3. Aktuelles Datum („Mittwoch, 23. Dezember“). Begrüssung: vor 11 Uhr „Guten Morgen“, vor 18 Uhr „Hallo“, danach „Guten Abend“.
- **Emoji der App:** passt zum Zweck und wechselt nicht mit der Tageszeit. Medikamente 💊, Ferienplaner ☀️, Garten 🌱, TV-Replay 📺, Ausschnitte ✂️, Streaming-CH 🍿, Neu im Stream ✨. Bei einer neuen App eines vorschlagen und bestätigen lassen.
- **Hilfe:** Chip „Hilfe“ (nur Text) rechts neben dem Titel auf jedem Haupt-Tab. Öffnet ein Bottom-Sheet mit Karten zum Aufklappen („Zeigen“ / „Zuklappen“).
- **Abschnitt:** Titel in Fredoka 17 links, Zähler-Pill rechts („3 offen“).
- **Tab-Leiste:** 4 Tabs, der letzte rechts heisst immer „Mehr“ (nie „Profil“ oder „Einstellungen“), 88 px hoch, aktiver Tab in App-Farbe mit hellem Pill (15 % Deckkraft) hinter dem Icon.
- **Darstellung:** steht ganz am Ende von „Mehr“, danach kommt nichts mehr. Umschalter mit drei Feldern: „☀️ Hell“, „🌙 Dunkel“, „Wie das Gerät“. Die Wahl bleibt auf dem Gerät gespeichert.
- **„+“-Button:** 62×62, Radius 22, leicht gedreht (−4°), App-Farbe mit farbigem Schatten, rechts unten über der Tab-Leiste. Öffnet immer ein Bottom-Sheet mit **drei Wegen: Foto · Aus Liste/Vorlage · Selbst eingeben**.
- **Knöpfe:** Primär schwarz (dunkel: weiss), 56 px hoch, Radius 18. Sekundär weisse Karte. Nie die App-Farbe für Knöpfe.
- **Chips:** 36 px, Radius 18, Karte mit Schatten; aktiv = Textfarbe gefüllt.
- **Erfolgsmoment:** Wenn alle fälligen Karten erledigt sind: Feier-Karte mit Konfetti, grossem Emoji, „Alles erledigt!“, nächster Termin und Serie („🔥 6 Tage in Folge“).
- **Beispieldaten:** neutrale Info-Karte „Das sind Beispiele · Ausblenden“; verschwinden mit dem ersten eigenen Eintrag. Keine separate Demo-Seite.
- **DAYEZO-Marke in der App:** Splash-Screen (Zeichen + DAYEZO + Claim auf #121315), kleine Marke (Zeichen 22 px + „DAYEZO“ Fredoka 16) über dem Titel im Willkommen-Screen. Sonst keine Marke in der UI.

## Einstieg (für alle Apps gleich)

1. **Willkommen** (1 Screen): Illustration oben, Titel mit Emoji, 1–2 Sätze Nutzen, 3 Pills, Primär „Los geht’s“-Aktion, Sekundär „Mit Beispiel ansehen“, optional Link „Rundgang ansehen“.
2. **Einrichtung als Karten** im Haupt-Tab mit Fortschritt („1 von 3“). Nächster Schritt = fällig, optionale Schritte grau. Darunter das Beispiel blass (50 %).
3. **Eine Frage pro Screen:** Fortschrittsbalken, grosse Auswahlkacheln (2 Spalten, Emoji + Wort), gute Standardwerte vorbelegt, „Weiter“ unten in Daumenreichweite, X schliesst ohne Datenverlust.
4. **Schnellstart:** Pflicht ist nur, was für das erste Ergebnis nötig ist (Ziel: unter 2 Minuten). Verfeinern kommt später als „Genauer machen“-Karten.
5. Keine API-Schlüssel, Konten oder lange Formulare vor dem ersten Ergebnis. Wo es sie braucht, unter „Mehr → Erweitert“ verstecken.

## Ton und Texte

Du-Form, kurz, warm, konkret. Ein Emoji pro Titel ist erlaubt, nicht in Statuszeilen. Zahlen mit Einheit („43 Min.“, „6 Giesskannen“). Gesundheits-Apps: freundlich, aber nie ratend; Hinweis „Kein Medizinprodukt“ sichtbar lassen. Schweizer Schreibweise (ss statt ß).

## App-Icon-Rezept

- **Kein Text im Icon.** Ein einziges, gefülltes Symbol, das die Kernaufgabe zeigt (Tropfen+Keimling, Kapsel, Sonne über Meer, Play+Kreuz, Funkeln, Bildschirm+Replay).
- Raster 1024 × 1024, Symbol in der mittleren Fläche (ca. 60 %), Details als Aussparung (Maske), nicht als zweite Farbe.
- **Hell (Standard):** Verlauf oben links → unten rechts (App-Farbe +22 % Weiss → App-Farbe → −14 % Schwarz). Symbol weiss mit Verlauf zu einem hellen Ton der App-Farbe.
- **3D-Touch:** dunklere Kante unter dem Symbol (gleiche Form, App-Farbe −42 %, 16 px nach unten versetzt), weicher Schatten (dy 34, Unschärfe 30), Wölbung der Kachel (oben +28 % Weiss, unten +22 % Schwarz), feine helle Innenkante.
- **Varianten:** Hell, Dunkel (dunkle Kachel #2A2D31→#141517, Symbol in aufgehellter App-Farbe), Getönt (iOS, Symbol hellgrau auf schwarz).
- **Export:** je Variante 1024-px-PNG quadratisch **ohne** Eckenrundung (das System rundet) + SVG. In Mockups mit Rundung 22,5 % zeigen.
- Prüfen auf Homescreen hell und dunkel, im DAYEZO-Ordner und in 29, 40 und 60 px. Name unter dem Icon kurz halten (≤ 12 Zeichen, z. B. „Garten“).
- Generator: `assets/icons.py` (Funktion `icon(app, farbe, mode, rounded)`); neue Symbole in `glyph()` ergänzen.

## DAYEZO-Zeichen

Der Abhak-Kreis mit Häkchen; der Ring besteht aus sechs Bögen in den sechs ersten App-Farben (Grün, Amber, Petrol, Rot, Violett, Indigo, im Uhrzeigersinn ab oben). Wortmarke „DAYEZO“ in Fredoka 600. Auf hell: schwarz #16181D, auf dunkel: #F2F3F5. Dateien: `assets/dayezo-zeichen.svg`, `assets/dayezo-zeichen-dunkel.svg`, Code in `assets/brand.py`.

## Mockups rendern (wenn kein Design-Tool vorhanden)

HTML mit den Tokens schreiben, Phone 390 × 844, mit Chrome headless rendern:
`google-chrome --headless=new --no-sandbox --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --screenshot=out.png file:///pfad/screen.html`.
Schriften aus `assets/fonts/` per `@font-face` laden. Breite Poster (> 2400 px) einzeln rendern, nicht in einer Schleife. Jedes Bild ansehen, bevor es geliefert wird.

## Checkliste vor dem Liefern

- [ ] App-Farbe nur bei Tab, „+“ und fälligen Aufgaben
- [ ] Jede Karte: Kachel links, Titel + 1 Zeile, Kreis 44 px rechts; nichts abgeschnitten, „+“ verdeckt keinen Kreis
- [ ] Startbildschirm: App-Name, Begrüssung mit App-Emoji, rechts „Hilfe“, zuletzt das Datum
- [ ] „Hilfe“ auf jedem Haupt-Tab, letzter Tab heisst „Mehr“, Darstellung ganz am Ende davon
- [ ] Hell und Dunkel geprüft
- [ ] Einstieg: erstes Ergebnis ohne Konto/Schlüssel, Pflichtschritte minimal
- [ ] Icon ohne Text, in 29 px erkennbar, alle drei Varianten exportiert
- [ ] Farbtabelle in diesem Skill aktualisiert, falls eine Reservefarbe vergeben wurde
