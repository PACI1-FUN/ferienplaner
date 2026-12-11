# Ferienplaner

Web-App zur Ferienplanung in einer einzigen Datei (`index.html`) plus Ortsfotos (`img/`).

- **Web-App (online, installierbar):** https://paci1-fun.github.io/ferienplaner/ – wird bei jedem Push auf `main` automatisch aktualisiert
- **Veröffentlicht (mit KI):** https://claude.ai/artifact/Bi5mjKKfLcjSDUYD4VipRa (privat, Version 9)
- **Lokal:** `index.html` im Browser öffnen – funktioniert ohne Server, aber ohne KI.

## Funktionen (Stand 11.12.2026)

**Assistent in 5 Schritten**
1. Reiseziel: Land, Region, Stadt; Ein Ziel / Rundreise / Kombination; Art der Ferien; Planungsumfang (Anreise & Unterkunft und/oder Programm vor Ort)
2. Reiseart: privat, geschäftlich oder beides (Arbeitstage); Mitreisende inkl. Familie mit Kinderalter und „Mit Hund“
3. Zeit & Anreise: Datum, Nächte, Abreiseort; mögliche Verkehrsmittel mit Reisezeit (ohne Empfehlung); bei Flug: Weg zum Flughafen und Abflughafen
4. Präferenzen: Interessen, Tempo, Budget, Unterkunft, besondere Wünsche, Notizen, Währung
5. Vorschlag: Tagesplan, Bildergalerie, Unterkünfte, Kostenschätzung, Plattformen

**Vorschlag verfeinern**
- Programmpunkte ersetzen/entfernen/hinzufügen, Nächte pro Station, Stationen hinzufügen/entfernen, Alternativen
- Tabs „Alles“ / „Anreise & Unterkunft“ / „Programm vor Ort“ mit Status (Offen, In Abklärung, Erledigt)
- Anbieter (z.B. Google Flights, Skyscanner) mit ✕ überall ausblendbar
- KI-Plan und Anpassungen per Freitext über Claude (nur in der veröffentlichten Version, Capability `sample`)

**Rundreisen:** Regionen und Länder mit mehreren Orten (z.B. Toskana: Florenz, Siena, Lucca, San Gimignano, Pisa); bei einer Rundreise werden die Nächte auf mehrere Stationen verteilt

**Auslassen:** Kategorien (z.B. Museen, Kirchen, Freizeitparks) und einzelne Sehenswürdigkeiten ausschliessen; ✕ im Tagesplan schliesst dauerhaft aus

**Verbindungen & Hotels:** pro Strecke Flüge (Flughafenpaare), Bahn, Nachtzug, Fernbus und Auto mit Reisezeit, groben Preisen und Suchlinks; pro Station Hotel-Vorschläge (bestbewertet, preiswert, nach Sternen, Ferienwohnungen) und in der Claude-Version konkrete Hotel-Tipps

**PDF:** „PDF erstellen“ erzeugt den Reiseplan als PDF (auch offline, jsPDF in `vendor/`); auf dem Handy öffnet sich das Teilen-Menü (Drucken, In Dateien sichern, Senden). „Drucken“ erscheint nur, wo der Browser drucken kann

**Design:** violetter Hintergrund, dunkle Karten, Linien-Icons in schwarzen Kreisen, Navigation unten auf dem Handy

**Anbieter-Links:** Booking.com, Hotels.com, Airbnb, GetYourGuide, Uber, Google Flights, Skyscanner, Trainline, SBB, DB, FlixBus, Rentalcars, Direct Ferries, Tripadvisor, Google Maps

## Aufbau

- `index.html` – Styles, Wissensbasis (65 Orte, Regionen, Abreiseorte, `IMAGES`) und App-Logik
- `img/*.jpg` – Fotos von Wikimedia Commons, nur freie Lizenzen (CC BY, CC BY-SA, CC0)
- `img/credits.json` – Urheber, Lizenz und Quelle je Foto (werden in der App angezeigt)

## Eigenständige Web-App (installierbar)

`webapp/` ist die fertige Web-App für jeden statischen Webhoster mit HTTPS (z.B. GitHub Pages, Netlify, Cloudflare Pages):
- installierbar auf Handy und Computer („Zum Home-Bildschirm“ bzw. Knopf „App installieren“)
- offline nutzbar (Service Worker speichert App und Fotos)
- Navigation unten auf dem Handy, App-Icon, Vollbild ohne Browserleiste
- ohne KI-Plan: Claude steht nur in der veröffentlichten Claude-Version zur Verfügung

Nach Änderungen an `index.html` neu bauen (macOS):

```bash
python3 tools/build_webapp.py
```

Lokal testen: `cd webapp && python3 -m http.server 8765`, dann http://localhost:8765 öffnen.

## Neu veröffentlichen

Claude-Version: `python3 tools/build_artifact.py` erzeugt `build/artifact.html` (vollständiges HTML-Dokument), das als `index.html` des Artifacts veröffentlicht wird. Fotos liegen dort schon und werden nur bei Änderungen neu hochgeladen.

Im Claude-Chat das Artifact mit `index.html` und allen `img/*.jpg` als Dateien unter derselben URL aktualisieren.
