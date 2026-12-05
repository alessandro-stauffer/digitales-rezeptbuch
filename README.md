# 🍽️ Mein eigenes digitales Rezeptbuch

**Programmierprojekt – Grundlagen Programmieren | Herbstsemester 2026**  
**Studiengang:** BSc Wirtschaftsinformatik  
**Team:** Jennifer Marti · Mai Breitenmoser · Agshayan Gangatharan · Alessandro Stauffer

Das **digitale Rezeptbuch** ist eine lokale, interaktive **Python-Konsolenanwendung**, mit der Rezepte erfasst, importiert, gespeichert und verwaltet werden können. Sie unterstützt unter anderem die Anpassung von Portionsgrössen, die Erstellung von Einkaufslisten, die Suche nach Zutaten sowie Favoriten und Allergiekennzeichnungen.

Die Anwendung ist für **eine Person an einem Computer** vorgesehen. Eine Anmeldung, ein Server und eine externe Datenbank werden nicht benötigt.

## 📝 Analyse

### Problemstellung

Rezepte liegen oft handschriftlich oder an unterschiedlichen Orten vor. Dadurch wird es schwierig, sie schnell wiederzufinden, Änderungen vorzunehmen oder Zutatenmengen für eine andere Anzahl Personen auszurechnen.

### Nutzungsszenario

Eine Benutzerin oder ein Benutzer trägt beispielsweise ein Familienrezept mit Namen, Portionen und Zutaten ein. Das Rezept bleibt in einer lokalen JSON-Datei gespeichert und kann beim nächsten Programmstart wieder angezeigt werden. Für ein Abendessen können die Zutatenmengen skaliert und aus mehreren ausgewählten Rezepten eine gemeinsame Einkaufsliste als PDF erstellt werden.

### Benutzerrolle

| Rolle | Beschreibung |
|---|---|
| Benutzerin / Benutzer | Erfasst und verwaltet eigene Rezepte, wählt Rezepte für die Zubereitung aus und nutzt Filter, Favoriten und Einkaufsliste. |

## ✅ Funktionen und User Stories

Alle zehn Funktionsoptionen sind über das Hauptmenü erreichbar. Die Zuordnung entspricht den User Stories in [`docs/Digitales-Rezeptbuch_User-Storys_V2.pdf`](docs/Digitales-Rezeptbuch_User-Storys_V2.pdf).

| Menü | Funktion | Bezug |
|---|---|---|
| `1` | Rezept manuell erfassen und speichern | US01, US09; Allergien aus US12 |
| `2` | Ein Rezept aus einer JSON-Datei importieren | US02, US09 |
| `3` | Gespeicherte Rezepte auflisten und Details anzeigen | US03 |
| `4` | Rezeptname, Portionen, Zutaten, Allergien oder Favoriten bearbeiten | US04 |
| `5` | Rezept nach Bestätigung löschen | US05 |
| `6` | Zutatenmengen für neue Portionszahlen skalieren | US06 |
| `7` | Gemeinsame Einkaufsliste erstellen und als PDF ausgeben | US07 |
| `8` | Rezepte nach Zutaten suchen | US08 |
| `9` | Favoriten anzeigen, hinzufügen und entfernen | US11 |
| `10` | Rezepte anhand hinterlegter Allergien ausschliessen | Zusatzfunktion / US12 |
| `0` | Programm beenden | US10 |

Die Menüs und Folgeaktionen erlauben an vielen Stellen die Rückkehr zum Hauptmenü, ohne das Programm neu starten zu müssen.

### Besonderheiten

- **Validierung:** Namen dürfen nicht leer sein; Portionen müssen positive Ganzzahlen sein, Zutatenmengen positive endliche Zahlen. Zugelassene Einheiten sind `g`, `ml` und `Stück`.
- **Rezeptskalierung:** Der Skalierungsfaktor ist `neue Portionen / ursprüngliche Portionen`. Das gespeicherte Originalrezept bleibt unverändert.
- **Gemeinsame Einkaufsliste:** Ein oder mehrere Rezepte auswählen, Portionszahlen anpassen und gleichnamige Zutaten mit derselben Einheit addieren. Ausgabe in der Konsole und als `einkaufsliste.pdf`.
- **Zutatenfilter:** Ein Rezept wird gefunden, wenn mindestens **eine** eingegebene Suchzutat als Teil eines Zutatennamens vorkommt (ohne Beachtung der Gross-/Kleinschreibung).
- **Allergien:** Auswahl aus neun Kategorien: Gluten, Laktose, Nüsse, Eier, Soja, Sesam, Krebstiere, Weichtiere und Fische. Der Filter berücksichtigt die manuell gespeicherten Kennzeichnungen.
- **Favoriten:** Rezepte können markiert, in einer Favoritenübersicht angezeigt und wieder aus den Favoriten entfernt werden.

## ✅ Erfüllung der Projektanforderungen

Die drei Kernanforderungen des Moduls sind im Projekt enthalten:

| Anforderung | Umsetzung |
|---|---|
| **Interaktive App** | Konsolenmenü mit Eingaben, nummerierter Rezeptauswahl und weiteren Navigationsmenüs |
| **Datenvalidierung** | Prüfungen in `validation.py` und den Eingabefunktionen; verständliche Rückmeldungen bei ungültigen Eingaben |
| **Dateiverarbeitung** | JSON-Rezepte laden, speichern und importieren; PDF-Einkaufsliste erzeugen |

## ⚙️ Installation und Programmstart

### Voraussetzungen

- **Python 3.12 oder neuer** (im Projekt werden f-Strings verwendet, die Python 3.12 voraussetzen).
- Ein Terminal, zum Beispiel in **Visual Studio Code**, PowerShell oder GitHub Codespaces.
- Die Python-Bibliothek **`reportlab`** für die PDF-Einkaufsliste.

Alle übrigen verwendeten Module (`json`, `math`, `os`, `subprocess`, `sys`, `importlib`) gehören zur Python-Standardbibliothek.

### 1. Projekt öffnen

Repository als ZIP herunterladen und entpacken oder mit Git klonen. Danach ein Terminal **im Projektordner** öffnen – dort, wo `main.py` liegt.

### 2. Abhängigkeit installieren

Empfohlen ist die einmalige Installation von ReportLab:

```bash
python -m pip install reportlab
```

Das Programm prüft beim Start zusätzlich selbst, ob `reportlab` vorhanden ist, und versucht es ansonsten automatisch über `pip` zu installieren. Dafür kann eine Internetverbindung erforderlich sein.

### 3. Programm starten

```bash
python main.py
```

Wenn der Befehl `python` auf deinem System nicht verfügbar ist, verwende den zum System passenden Python-Aufruf, z. B. `python3 main.py`.

Nach dem Start wird das Hauptmenü angezeigt:

```text
=== Digitales Rezeptbuch ===
1. Rezept erfassen
2. Rezept importieren
3. Rezepte anzeigen
4. Rezept bearbeiten
5. Rezept löschen
6. Rezept skalieren
7. Einkaufsliste erstellen
8. Nach Zutaten filtern
9. Favoriten
10. Rezepte nach Allergien anzeigen
0. Programm beenden
```

Die Auswahl erfolgt durch Eingabe der jeweiligen Zahl.

**Wichtig:** Das Programm mit dem Projektordner als aktuellem Arbeitsverzeichnis starten, da `data/recipes.json` und `einkaufsliste.pdf` über relative Pfade gelesen bzw. geschrieben werden.

## 📥 Rezept aus einer JSON-Datei importieren

Unter Menüpunkt `2` kann der Pfad einer Datei mit **einem einzelnen Rezept** angegeben werden. Eine Beispieldatei ist bereits vorhanden:

```text
data/import_tomatensuppe.json
```

Das unterstützte Format sieht so aus:

```json
{
    "name": "Tomatensuppe",
    "portions": 4,
    "ingredients": [
        {"name": "Tomaten", "amount": 500.0, "unit": "g"},
        {"name": "Wasser", "amount": 300.0, "unit": "ml"}
    ]
}
```

**Pflichtangaben:** Rezeptname, positive ganze Portionszahl und mindestens eine Zutat mit Name, positiver Menge und erlaubter Einheit. Ungültige Dateien werden mit einer Fehlermeldung abgelehnt.

Beim erfolgreichen Import vergibt das Programm eine eigene Rezept-ID und setzt `favorite` auf `false` sowie `allergies` auf eine leere Liste. Ein bereits vorhandener Rezeptbestand bleibt erhalten.

**Hinweis:** Ein Import von Rezepten aus PDF- oder Word-Dateien ist in dieser Version nicht vorgesehen. PDFs werden ausschliesslich für Einkaufslisten **erstellt**.

## 📂 Projektstruktur

```text
digitales-rezeptbuch/
├── main.py                         # Programmstart und Hauptmenü
├── navigation.py                   # Konsole leeren und Folgemenüs
├── setup_dependencies.py           # Prüfung/Installation von ReportLab
├── recipe_input.py                # Rezepte erfassen und JSON importieren
├── recipe_display.py              # Rezeptliste und Detailanzeige
├── recipe_edit.py                 # Rezepte bearbeiten
├── recipe_delete.py               # Rezepte löschen
├── recipe_management.py           # Eindeutige Rezept-IDs
├── recipe_tools.py                # Skalierung und PDF-Einkaufsliste
├── recipe_features.py             # Zutatenfilter, Allergien, Favoriten
├── storage.py                     # JSON lesen, schreiben und importieren
├── validation.py                  # Eingaben und Importdaten prüfen
├── data/
│   ├── recipes.json               # Gespeicherte Rezepte
│   └── import_tomatensuppe.json    # Beispiel für einen JSON-Import
├── docs/
│   ├── design.md                   # Technische Projektdokumentation
│   ├── Digitales-Rezeptbuch_User-Storys_V2.pdf
│   └── Digitales-Rezeptbuch_User-Storys_V2.docx
└── README.md                       # Diese Datei
```

Bei der Erstellung einer Einkaufsliste wird zusätzlich `einkaufsliste.pdf` im aktuellen Arbeitsverzeichnis erzeugt.

### Speicherung

Alle Rezepte werden dauerhaft in **`data/recipes.json`** gespeichert. Ein Rezept enthält die Felder `id`, `name`, `portions`, `ingredients`, `favorite` und `allergies`. Ist die Datei nicht vorhanden, beginnt das Programm mit einer leeren Rezeptliste. Eine vorhandene Datei mit fehlerhaftem JSON führt dagegen zu einem Fehler, um die Daten nicht unbemerkt zu überschreiben.

## 🧪 Validierung und Tests

Die wichtigsten Prüfungen sind:

- Leere Rezept- und Zutatennamen werden abgewiesen.
- Portionszahlen und Zutatenmengen müssen grösser als null sein; unendliche Mengen und `NaN` werden abgewiesen.
- Als Einheiten werden nur `g`, `ml` und `Stück` akzeptiert.
- Der JSON-Import prüft die erforderliche Struktur und behandelt fehlende bzw. beschädigte Dateien.
- Vor dem Löschen wird eine Bestätigung verlangt; die letzte Zutat eines Rezepts kann beim Bearbeiten nicht gelöscht werden.
- Ungültige Menüeingaben werden angezeigt und können erneut eingegeben werden.

Im übergebenen Projektstand ist **keine separate automatisierte Testsuite** enthalten. Die technische Dokumentation unter [`docs/design.md`](docs/design.md) beschreibt den geprüften Funktionsstand und die bekannten Einschränkungen ausführlicher.

## 👥 Team und Beiträge

Die Zuteilung ist dem User-Story-Dokument des Teams entnommen:

| Teammitglied | Zuständige User Stories | Schwerpunkt |
|---|---|---|
| **Alessandro Stauffer** | US01, US02, US09 | Rezepterfassung, JSON-Import und Eingabevalidierung |
| **Jennifer Marti** | US03, US04, US05 | Rezeptanzeige, Bearbeiten und Löschen |
| **Agshayan Gangatharan** | US06, US07, US10 | Skalierung, Einkaufsliste und Navigation |
| **Mai Breitenmoser** | US08, US11, US12 | Zutatenfilter, Favoriten und Allergiefunktionen |

Die Module wurden für die gemeinsame Anwendung integriert. Die Mitarbeit und die Entwicklungsschritte können anhand der GitHub-Commits und Pull Requests nachvollzogen werden.

## 🤝 Zusammenarbeit und Dokumentation

Der Code ist in thematisch getrennte Module gegliedert. Änderungen wurden innerhalb des Teams über GitHub abgestimmt. Die ausführlichere Beschreibung von Datenmodell, Funktionsbaum, Kontrollfluss und Architekturentscheidungen befindet sich in [`docs/design.md`](docs/design.md).

Die Vorgaben aus den **Projektrichtlinien Grundlagen Programmieren HS26** und die **[README-Vorlage des PizzaRP-Pizzeria-Reference-Projects](https://github.com/Python-Foundations-Programming/PizzaRP-Pizzeria-Reference-Project)** dienten als Orientierung. Die Implementierung und die Inhalte beschreiben das eigene Rezeptbuch-Projekt.

