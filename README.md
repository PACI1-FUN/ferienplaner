# Ferienplaner

Web-App zur Ferienplanung in einer einzigen Datei (`index.html`) plus Ortsfotos (`img/`).

- **Web-App (online, installierbar):** https://paci1-fun.github.io/ferienplaner/ – wird bei jedem Push auf `main` automatisch aktualisiert
- **Veröffentlicht (mit KI):** https://claude.ai/artifact/Bi5mjKKfLcjSDUYD4VipRa (privat, Version 14)
- **Lokal:** `index.html` im Browser öffnen – funktioniert ohne Server, aber ohne KI.

## Funktionen (Stand 22.12.2026)

**Reiseideen:** mehrere Ideen nebeneinander sammeln („Meine Reiseideen“, erreichbar oben im Reise-Tab und unter Mehr): neue Idee anlegen (die bisherige bleibt), öffnen, als Vorlage kopieren, löschen. Gespeichert unter `ferienplaner.trips.v1`; die Beispielreise wird nicht gespeichert

**Mitreisende:** genau eine Wahl (allein, als Paar, Familie mit Kindern, Freunde, Kollegen), dazu „Mit Hund“. Allein und als Paar ohne Kinder; Kinder führen zu „Familie mit Kindern“

**Abflughafen:** die nächsten Flughäfen ab dem Abreiseort (mit Distanz, mindestens ein grosser) per Klick wählbar; keine erfundenen Flughäfen

**Geschäftsreise:** verplante Zeit von–bis (für alle Termintage, pro Tag änderbar); danach „Frei bis zum Abendessen“ mit 3–4 Ideen, die zeitlich noch passen

**Abendessen:** Standard 19:00, früher oder später wählbar; Küche (italienisch, französisch, asiatisch …) wählen; Restaurantauswahl und Hotelauswahl nach Preisklasse aus OpenStreetMap, dazu Suchlinks

**Orte online:** Orte, die nicht in der App gespeichert sind, werden online gesucht (Open-Meteo für die Lage, Wikipedia für Sehenswürdigkeiten, Wikidata/Wikimedia Commons für freie Fotos mit Lizenz, OpenStreetMap/Overpass für Hotels und Restaurants). Zwischenspeicher `ferienplaner.orte.v1`; abschaltbar unter Mehr → Hilfe und Datenschutz

**Datenschutz:** „Hilfe und Datenschutz“ unter Mehr und auf der Startseite: was gespeichert wird, wohin sich die App verbindet, „Alle Daten löschen“

**Einstieg:** Willkommen mit Beispielreise, danach vier Schritte mit je einer Frage (Ziel, Mitreisende, Zeit & Anreise, Vorlieben). Nach dem Ziel geht es jederzeit „Direkt zum Vorschlag“; Datum und Abreiseort lassen sich nachtragen.

**Vier Tabs**
- **Reise:** Kopfkarte, Route mit grossen Fotos, „Vorschlag anpassen“ direkt sichtbar (Tempo, Budget, Nächte, neue Ideen), darunter „Wenn’s konkret wird“: Checkliste (Fahrten, Unterkünfte, Pass, Packen) mit „Erledigt“ und „In Abklärung“; unterwegs das Programm von heute
- **Programm:** Tag für Tag, Foto am ersten Tag jeder Station; „Anderer Vorschlag“ zeigt 3–4 Alternativen; Antippen zeigt Links, Verbindungen und Alternativen. Selbst gewählte Programmpunkte („Deine Wahl“) bleiben beim Anpassen und bei neuen Ideen erhalten, auf ihrem Tag
- **Packliste:** rund 60–90 Sachen in aufklappbaren Gruppen (Dokumente & Geld, Kleider, Bad & Gesundheit, Technik, unterwegs, Strand/Berge/Sport, Kinder, Hund, Termine, vor der Abreise zu Hause), passend zu Dauer, Jahreszeit, Land, Ferienart, Kindern, Hund und Terminen
- **Mehr:** Angaben bearbeiten, Vorschlag anpassen, Verbindungen, Unterkünfte, Kosten, Plattformen, Reiseplan teilen, Name, hell/dunkel

**„+“** ergänzt je nach Tab Aufgaben, Programmpunkte oder Packsachen: per Foto, aus einer Liste oder selbst eingegeben; dazu „Neue Reiseidee“ und „Meine Reiseideen“. Fotos bleiben auf dem Gerät (IndexedDB).

**Vorschlag anpassen:** Tempo, Budget, Interessen, Nächte pro Station, Stationen hinzufügen/weglassen, neue Ideen; Anbieter überall ausblendbar. KI-Plan und Anpassungen per Freitext über Claude nur in der veröffentlichten Version (Capability `sample`)

**Zeitlogik:** Jeder Programmpunkt hat eine grobe Dauer inklusive Weg, jeder Tag ein Zeitbudget je nach Tempo und Fahrzeit. Ein Tagesausflug füllt seinen Tag allein und kommt erst nach einem vollen Tag in der Stadt. Städte beginnen mit einer Stadtrundfahrt (kleinere Orte mit einem Altstadt-Rundgang); bei später Ankunft am nächsten Tag. Wählt man selbst etwas, fallen Vorschläge weg, für die keine Zeit bleibt.

**Mehr Vorschläge:** grosse Städte haben 15–30 Programmpunkte; reicht das für den Aufenthalt nicht, ergänzt die App online aus Wikipedia und zuletzt mit allgemeinen Ideen

**Rundreisen:** Regionen und Länder mit mehreren Orten (z.B. Toskana: Florenz, Siena, Lucca, San Gimignano, Pisa); bei einer Rundreise werden die Nächte auf mehrere Stationen verteilt

**Auslassen:** Kategorien (z.B. Museen, Kirchen, Freizeitparks) und einzelne Sehenswürdigkeiten ausschliessen; ✕ im Tagesplan schliesst dauerhaft aus

**Verbindungen & Hotels:** pro Strecke Flüge (Flughafenpaare), Bahn, Nachtzug, Fernbus und Auto mit Reisezeit, groben Preisen und Suchlinks; pro Station Hotel-Vorschläge (bestbewertet, preiswert, nach Sternen, Ferienwohnungen) und in der Claude-Version konkrete Hotel-Tipps

**PDF:** „PDF erstellen“ erzeugt den Reiseplan als PDF (auch offline, jsPDF in `vendor/`); auf dem Handy öffnet sich das Teilen-Menü (Drucken, In Dateien sichern, Senden). „Drucken“ erscheint nur, wo der Browser drucken kann

**Sprache:** Auswahl beim ersten Start und unter Mehr (Deutsch, Englisch, Französisch, Italienisch), gespeichert unter `ferienplaner.sprache`. Übersetzt sind bisher nur die Sprachauswahl, der DAYEZO-Eintrag und der Name der App ganz am Ende von Mehr (Skript `DZ`)

**Design:** DAYEZO-Design-System (`.claude/skills/dayezo-ui-app/`), App-Farbe Petrol #00809D, hell und dunkel, Schriften Fredoka und Nunito lokal in `fonts/` (SIL Open Font License)

**Anbieter-Links:** Booking.com, Hotels.com, Airbnb, GetYourGuide, Uber, Google Flights, Skyscanner, Trainline, SBB, DB, FlixBus, Rentalcars, Direct Ferries, Tripadvisor, Google Maps

## Aufbau

- `index.html` – Styles, Wissensbasis (65 Orte, Regionen, Abreiseorte, `IMAGES`) und App-Logik
- Gespeichert wird im Browser unter `ferienplaner.v1` (Reise) und `ferienplaner.ui` (Name, Darstellung). Reisen aus älteren Versionen übernimmt `migrate()`
- `fonts/` – Schriften mit Lizenztexten
- `assets/icon-1024.png`, `assets/icon.svg` – App-Icon
- `img/*.jpg` – Fotos von Wikimedia Commons, nur freie Lizenzen (CC BY, CC BY-SA, CC0)
- `img/credits.json` – Urheber, Lizenz und Quelle je Foto (werden in der App angezeigt)

## Eigenständige Web-App (installierbar)

`webapp/` ist die fertige Web-App für jeden statischen Webhoster mit HTTPS (z.B. GitHub Pages, Netlify, Cloudflare Pages):
- installierbar auf Handy und Computer („Zum Home-Bildschirm“ bzw. Knopf „App installieren“)
- offline nutzbar (Service Worker speichert App und Fotos)
- Navigation unten auf dem Handy, App-Icon, Vollbild ohne Browserleiste
- ohne KI-Plan: Claude steht nur in der veröffentlichten Claude-Version zur Verfügung

Nach Änderungen an `index.html` neu bauen (macOS, sonst mit Pillow für die Icons):

```bash
python3 tools/build_webapp.py
```

Lokal testen: `cd webapp && python3 -m http.server 8765`, dann http://localhost:8765 öffnen.

## Neu veröffentlichen

Claude-Version: `python3 tools/build_artifact.py` erzeugt `build/artifact.html` (vollständiges HTML-Dokument), das als `index.html` des Artifacts veröffentlicht wird. Fotos liegen dort schon und werden nur bei Änderungen neu hochgeladen; die Schriften aus `fonts/` müssen seit dem DAYEZO-Design einmal mit hochgeladen werden.

Im Claude-Chat das Artifact mit `index.html`, allen `img/*.jpg` und `fonts/*.woff2` als Dateien unter derselben URL aktualisieren.
