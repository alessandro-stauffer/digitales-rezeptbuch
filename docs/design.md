# Digitales Rezeptbuch – Programmdesign

**Modul:** Grundlagen Programmieren, Herbstsemester 2026  
**Projekt:** Mein eigenes digitales Rezeptbuch  
**Team:** Jennifer Marti, Mai Breitenmoser, Agshayan Gangatharan, Alessandro Stauffer  


## 1. Projektübersicht

Das digitale Rezeptbuch ist eine lokal ausgeführte Python-Kommandozeilenanwendung (CLI). Eine Person kann Rezepte erfassen, aus JSON-Dateien importieren, anzeigen, bearbeiten und löschen. Zusätzlich unterstützt das Programm die Umrechnung von Zutatenmengen, die Erstellung einer gemeinsamen Einkaufsliste als PDF, die Suche nach Zutaten, die Filterung nach hinterlegten Allergien und eine Favoritenübersicht.

**Ausgangsproblem:** Handschriftliche oder verstreut gespeicherte Rezepte sind schwer wiederzufinden, zu ändern und für andere Portionszahlen zu verwenden. Das Programm führt sie in einer lokalen Rezeptdatei zusammen.

**Nutzungsszenario:** Eine Person übernimmt beispielsweise ein Familienrezept, speichert Zutaten und Portionenzahl, passt es bei Bedarf für Gäste an und erstellt aus einem oder mehreren Rezepten eine Einkaufsliste.

**Benutzerrolle:** Die Anwendung ist für eine einzelne lokale Benutzerin oder einen einzelnen lokalen Benutzer ohne Anmeldung und ohne getrennte Benutzerkonten vorgesehen.


### 1.1 Anforderungen des Moduls

Die drei Mindestanforderungen aus den Projektrichtlinien werden wie folgt umgesetzt:

| Anforderung | Realisierung |
|---|---|
| Interaktive Konsolenanwendung | Hauptmenü, nummerierte Rezeptauswahl, Eingabe- und Folgemenüs über `input()` |
| Datenvalidierung | Prüfung von Texten, positiven Zahlen, Mengeneinheiten, Ja/Nein-Antworten und JSON-Importdaten |
| Dateiverarbeitung | Lesen und Schreiben von `data/recipes.json`, Import einer externen JSON-Datei, Ausgabe `einkaufsliste.pdf` |

## 2. Datenmodell

Die Anwendung hält die Rezeptdaten im Arbeitsspeicher als **Liste von Dictionaries**. Ein Rezept besitzt eine eindeutige ID innerhalb der gespeicherten Liste, Stammdaten, eine Zutatenliste sowie Felder für Favoriten und Allergien.

### 2.1 Rezept

| Schlüssel | Python-Typ | Bedeutung |
|---|---|---|
| `id` | `int` | Identifikationsnummer des Rezepts |
| `name` | `str` | Nicht leerer Rezeptname |
| `portions` | `int` | Positive Anzahl Portionen |
| `ingredients` | `list[dict]` | Mindestens eine Zutat mit Name, Menge und Einheit |
| `favorite` | `bool` | `True` für Favoriten, ansonsten `False` |
| `allergies` | `list[str]` | Manuell ausgewählte Allergietypen; eine leere Liste ist zulässig |

Beispiel eines gespeicherten Rezepts:

```json
{
    "name": "Tomatensuppe",
    "portions": 4,
    "ingredients": [
        {"name": "Tomaten", "amount": 500.0, "unit": "g"},
        {"name": "Wasser", "amount": 300.0, "unit": "ml"}
    ],
    "id": 1,
    "favorite": false,
    "allergies": []
}
```


### 2.2 Zutat

Jeder Eintrag in `ingredients` ist ein Dictionary mit drei Feldern:

| Schlüssel | Python-Typ | Regel |
|---|---|---|
| `name` | `str` | Darf nicht leer sein oder ausschliesslich aus Leerzeichen bestehen |
| `amount` | `float` bzw. `int` beim Import | Positive, endliche Zahl |
| `unit` | `str` | Erlaubte Einheiten: `g`, `ml`, `Stück` |

Die Konsoleneingabe wandelt Zutatenmengen mit `float()` um. `validate_unit()` akzeptiert die Einheiten auch unabhängig von Gross-/Kleinschreibung und gibt die normierte Form zurück. Beim JSON-Import wird die Einheit überprüft, aber der ursprüngliche Feldwert beim Speichern nicht nochmals normalisiert.

### 2.3 IDs und Listenpositionen

`recipe_management.generate_next_id(recipes)` sucht die grösste vorhandene ID und gibt diesen Wert plus eins zurück. Bei einer leeren Liste wird `1` vergeben. `add_recipe_id(recipe, recipes)` trägt die neue ID im Rezept ein.

Für die **Auswahl am Bildschirm** verwendet das Programm hingegen eine fortlaufend nummerierte Liste: Die Eingabe `1` bezeichnet das erste angezeigte Rezept und wird intern in den Listenindex `0` umgerechnet. Dieser Menüindex ist **nicht** mit dem gespeicherten Feld `id` gleichzusetzen. Nach Löschungen können die gespeicherten IDs Lücken enthalten.

### 2.4 Allergietypen

Die feste Liste `ALLERGIES` in `recipe_features.py` umfasst neun Einträge:

1. Gluten
2. Laktose
3. Nüsse
4. Eier
5. Soja
6. Sesam
7. Krebstiere
8. Weichtiere
9. Fische

Allergien werden vom Benutzer ausgewählt und nicht automatisch aus den Zutaten abgeleitet. Eine leere Allergieliste bedeutet daher **keine Allergien hinterlegt** und ist keine Garantie für Allergiefreiheit.

## 3. Datenspeicherung und Dateien

### 3.1 Lokale JSON-Datenbank

Die dauerhafte Speicherung erfolgt in `data/recipes.json`, einer JSON-Liste mit allen Rezepten.

- `storage.load_recipes()` liest die Liste mit `json.load()` und UTF-8.
- Falls `data/recipes.json` fehlt, liefert `load_recipes()` die leere Liste `[]` zurück.
- Wenn die Datei syntaktisch ungültiges JSON enthält, wird eine Fehlermeldung ausgegeben und der `JSONDecodeError` weitergereicht. Dadurch wird die beschädigte Datei nicht stillschweigend überschrieben.
- `storage.save_recipes(recipes)` schreibt die **gesamte Liste** mit `json.dump(..., ensure_ascii=False, indent=4)` in dieselbe Datei.
- Beim Erstellen, Importieren, Bearbeiten, Löschen und Ändern von Favoriten werden die geänderten Rezeptdaten gespeichert. Reines Anzeigen, Filtern und Skalieren verändert die gespeicherten Rezepte nicht.

**Wichtig:** Der Pfad `data/recipes.json` ist relativ zum aktuellen Arbeitsverzeichnis. Das Programm sollte daher aus dem Stammordner des Repositorys gestartet werden.

### 3.2 JSON-Rezeptimport

`storage.import_recipe(file_path)` liest **ein einzelnes Rezept als JSON-Objekt**. Das minimale Importformat lautet:

```json
{
    "name": "Tomatensuppe",
    "portions": 4,
    "ingredients": [
        {"name": "Tomaten", "amount": 500, "unit": "g"},
        {"name": "Wasser", "amount": 300, "unit": "ml"}
    ]
}
```

Eine solche Beispieldatei liegt unter `data/import_tomatensuppe.json` vor. `validation.validate_import_recipe()` prüft die erforderlichen Felder und Werte vor der Übernahme.

`recipe_input.import_new_recipe()` übernimmt aus dem geprüften JSON nur `name`, `portions` und `ingredients` auf der obersten Ebene. Eine eventuell mitgelieferte ID wird nicht übernommen; die Anwendung erzeugt eine eigene ID. Danach setzt sie `favorite = False` und `allergies = []` und speichert die gesamte Rezeptliste. Weitere Felder auf **Rezept-Ebene** werden ignoriert, zusätzliche Felder in den Zutaten-Dictionaries dagegen nicht ausdrücklich entfernt.

Dateifehler wie eine nicht gefundene Datei, fehlende Zugriffsrechte, einen ungültigen Pfad, unlesbaren Text und beschädigtes JSON behandelt `import_recipe()` mit einer Meldung und dem Rückgabewert `None`. Ungültige Rezeptdaten werden nicht importiert.

**Abgrenzung:** Der Import verarbeitet JSON, nicht PDF, DOCX, Bilder oder eine Liste mehrerer Rezepte in einer Datei.

### 3.3 PDF-Ausgabe

Die Einkaufsliste wird zusätzlich zur Konsolenausgabe mit `reportlab.pdfgen.canvas` in die Datei **`einkaufsliste.pdf`** geschrieben. Die Datei wird im aktuellen Arbeitsverzeichnis angelegt; bei einer erneuten Erstellung wird derselbe Dateiname verwendet. Bei langen Listen erzeugt die Funktion weitere PDF-Seiten. Ein `PermissionError` beim Speichern wird abgefangen und mit einem Hinweis angezeigt.

## 4. Grundprinzipien und Architekturentscheidungen

Die Anwendung folgt einer einfachen Aufteilung in **Eingabe – Verarbeitung – Ausgabe**:

| Bereich | Beispiele |
|---|---|
| Eingabe | `input()` im Hauptmenü, bei Rezeptfeldern, bei Rezeptauswahl und Filtern; `json.load()` für Dateidaten |
| Verarbeitung | Validierung, ID-Vergabe, Mengenberechnung, Zusammenführen von Zutaten, Filterung und Favoritenstatus |
| Ausgabe | `print()` für die Konsole, `json.dump()` für Rezepte, ReportLab für die PDF-Einkaufsliste |


## 5. Modulstruktur

### 5.1 Modulübersicht und Verantwortlichkeiten

| Datei | Zuständigkeit | User Stories / Team-Schwerpunkt |
|---|---|---|
| `main.py` | Programmstart, Anzeige und Steuerung des Hauptmenüs | US10 / Agshayan und Integration |
| `setup_dependencies.py` | Prüfen und bei Bedarf Installieren von ReportLab | Technische Unterstützung |
| `navigation.py` | Konsole leeren, allgemeines Folgemenü | US10 / Navigation |
| `recipe_input.py` | Manuelle Rezepterfassung und JSON-Import | US01, US02 / Alessandro |
| `validation.py` | Prüfung von Texteingaben, Zahlen, Einheiten und Importdaten | US09 / Alessandro |
| `storage.py` | Rezepte als JSON laden/speichern; JSON-Import lesen | US02 / Alessandro und gemeinsame Datenhaltung |
| `recipe_management.py` | IDs erzeugen und Rezepten zuweisen | US01, US02 / Alessandro |
| `recipe_display.py` | Rezeptliste, Rezeptauswahl und Detailansicht | US03 / Jennifer |
| `recipe_edit.py` | Rezeptnamen, Portionen, Zutaten, Allergien und Favoriten bearbeiten | US04 / Jennifer |
| `recipe_delete.py` | Rezept mit Sicherheitsabfrage löschen | US05 / Jennifer |
| `recipe_tools.py` | Rezeptmengen skalieren und gemeinsame Einkaufsliste einschliesslich PDF erstellen | US06, US07 / Agshayan |
| `recipe_features.py` | Zutaten-/Allergiefilter, Allergieauswahl und Favoritenverwaltung | US08, US11, US12 / Mai |

Die Zuständigkeiten orientieren sich an den User Stories. Geteilte Funktionen – beispielsweise die Allergieauswahl in der Rezepterfassung – werden modulübergreifend verwendet.

### 5.2 Zusammenarbeit der Module

```text
main.py
  ├── setup_dependencies.py       (ReportLab beim Start sicherstellen)
  ├── recipe_input.py             (Erfassen, JSON-Import)
  │     ├── validation.py         (Eingaben prüfen)
  │     ├── recipe_features.py    (Allergien auswählen)
  │     ├── recipe_management.py  (ID vergeben)
  │     └── storage.py            (JSON laden und speichern)
  ├── recipe_display.py           (Rezeptauswahl, Details)
  ├── recipe_edit.py              (Änderungen am Rezept)
  ├── recipe_delete.py            (Bestätigung, Löschen)
  ├── recipe_tools.py             (Skalierung, Einkaufsliste, PDF)
  ├── recipe_features.py          (Filter und Favoriten)
  └── navigation.py               (Bildschirm und Folgemenüs)

Gemeinsame Datenbasis: data/recipes.json
```



## 6. Function Tree und User Stories

### 6.1 Funktionsbaum des finalen Programms

```text
main()
├── show_menu()
├── create_recipe()
│   ├── ask_recipe()
│   │   ├── ask_recipe_name() / ask_portions() / ask_ingredients()
│   │   └── ask_recipe_allergies()
│   ├── add_recipe_id()
│   └── load_recipes() / save_recipes()
├── import_new_recipe()
│   ├── import_recipe() -> validate_import_recipe()
│   ├── add_recipe_id()
│   └── load_recipes() / save_recipes()
├── show_recipes() -> select_recipe() -> details_recipe()
├── edit_recipe() -> [Änderungsfunktionen] -> save_recipes()
├── delete_recipe() -> select_recipe() -> save_recipes()
├── scale_recipe_menu() -> scale_recipe()
├── shopping_list_menu()
│   ├── select_recipes_for_shopping_list() / collect_scaled_ingredients()
│   ├── scale_recipe() -> create_shopping_list()
│   ├── combine_ingredients()
│   ├── print_shopping_list()
│   └── create_shopping_list_pdf()
├── ingredient_filter() -> filter_by_ingredients() -> input_ingredients()
├── edit_favorites() -> show_favorites() / change_favorite_status()
└── allergies_filter() -> filter_by_allergies() -> select_allergies()

Gemeinsam: navigation.clear_screen(), navigation.choose_next_action()
```

### 6.2 Wichtige Funktionen je Modul

| Modul | Funktionen | Aufgabe |
|---|---|---|
| `main.py` | `show_menu()`, `main()` | Eingabegesteuertes Hauptmenü |
| `navigation.py` | `clear_screen()`, `choose_next_action(options)` | Konsole leeren und Folgeaktion aus festgelegten Optionen wählen |
| `recipe_input.py` | `ask_recipe_name()`, `ask_portions()`, `ask_ingredient_name()`, `ask_ingredient_amount()`, `ask_ingredient_unit()`, `ask_ingredient()`, `ask_ingredients()`, `ask_recipe()` | Validierte Daten für ein neues Rezept erfassen |
| `recipe_input.py` | `create_recipe()`, `import_new_recipe()` | Rezept erfassen/importieren, ID ergänzen, speichern und weiter navigieren |
| `validation.py` | `validate_text()`, `validate_portions()`, `validate_amount()`, `validate_unit()`, `validate_yes_no()`, `validate_import_recipe()` | Eingaben und JSON-Importformat prüfen |
| `recipe_management.py` | `generate_next_id()`, `add_recipe_id()` | Rezeptidentifikation |
| `storage.py` | `load_recipes()`, `save_recipes()`, `import_recipe()` | Lokale Dateiverarbeitung |
| `recipe_display.py` | `select_recipe()`, `details_recipe()`, `show_recipes()` | Liste und Details anzeigen |
| `recipe_edit.py` | `edit_recipe()`, `print_edit_menu()`, `change_recipe_name()`, `change_portions()`, `add_ingredients()`, `remove_ingredient()`, `change_ingredient()`, `edit_ingredient_details()`, `change_allergies()`, `change_favorit()`, `ask_next_action()` | Unterschiedliche Rezeptfelder ändern und Änderungen sichern |
| `recipe_delete.py` | `delete_recipe()` | Ausgewähltes Rezept nach Bestätigung löschen |
| `recipe_tools.py` | `scale_recipe()`, `scale_recipe_menu()`, `create_shopping_list()`, `select_recipes_for_shopping_list()`, `collect_scaled_ingredients()`, `combine_ingredients()`, `print_shopping_list()`, `create_shopping_list_pdf()`, `shopping_list_menu()` | Skalierung, gemeinsame Einkaufsliste und PDF |
| `recipe_features.py` | `print_allergies()`, `select_allergies()`, `ask_recipe_allergies()`, `input_ingredients()`, `filter_by_ingredients()`, `ingredient_filter()`, `filter_by_allergies()`, `allergies_filter()` | Allergieauswahl sowie Zutaten- und Allergiefilter |
| `recipe_features.py` | `ask_recipe_number()`, `ask_favorite_action()`, `get_favorites()`, `show_favorites()`, `change_favorite_status()`, `edit_favorites()` | Favoriten anzeigen und ändern |
| `setup_dependencies.py` | `install_dependencies()` | Installation der benötigten PDF-Bibliothek sicherstellen |


## 7. Main Decision and Control Flow

### 7.1 Programmstart

Beim Ausführen von `python main.py` wird zunächst `install_dependencies()` aus `setup_dependencies.py` aufgerufen. Ist `reportlab` nicht installiert, versucht das Programm die Bibliothek mit `pip` zu installieren und beendet sich bei einem Installationsfehler mit einer Meldung.

Anschliessend importiert `main.py` die Fachmodule und startet über `if __name__ == "__main__": main()` die Hauptschleife. `show_menu()` zeigt die Optionen an; `main()` liest die Auswahl als Text ein. `0` beendet das Programm, alle anderen definierten Eingaben rufen ein Menümodul auf. Unbekannte Optionen lösen eine Hinweismeldung aus.

### 7.2 Menüsteuerung

| Eingabe | Hauptmenü | Aufgerufene Funktion |
|---|---|---|
| `1` | Rezept erfassen | `create_recipe()` |
| `2` | Rezept importieren | `import_new_recipe()` |
| `3` | Rezepte anzeigen | `show_recipes()` |
| `4` | Rezept bearbeiten | `edit_recipe()` |
| `5` | Rezept löschen | `delete_recipe()` |
| `6` | Rezept skalieren | `scale_recipe_menu()` |
| `7` | Einkaufsliste erstellen | `shopping_list_menu()` |
| `8` | Nach Zutaten filtern | `ingredient_filter()` |
| `9` | Favoriten | `edit_favorites()` |
| `10` | Rezepte nach Allergien anzeigen | `allergies_filter()` |
| `0` | Programm beenden | `break` in `main()` |

Mit `navigation.choose_next_action(options)` erscheinen nach vielen Aktionen Folgemenüs. Die Funktion akzeptiert nur die in `options` vorhandenen Auswahlwerte und fragt bei ungültigen Eingaben erneut nach. `clear_screen()` löscht den Konsoleninhalt unter Windows mit `cls`, unter anderen Betriebssystemen mit `clear` und sendet zusätzlich eine ANSI-Sequenz.

### 7.3 Ablauf: Rezept manuell erfassen (US01/US09/US12)

```text
Menüpunkt 1
   ↓
create_recipe(): Bildschirm leeren, Überschrift zeigen, Rezepte laden
   ↓
ask_recipe_name() → validate_text() ["z": zurück]
   ↓
ask_portions() → validate_portions() [positive Ganzzahl]
   ↓
ask_ingredients() → ask_ingredient() wiederholen
   └── Name → Menge → Einheit → weitere Zutat? (j/n)
   ↓
Bildschirm leeren → ask_recipe_allergies()
   └── Allergien 1–9 wählen, Abschluss mit "fertig"
   ↓
add_recipe_id() → recipes.append() → save_recipes()
   ↓
Bildschirm leeren → Erfolgsanzeige mit Rezeptdetails
   ↓
Folgemenü: weiteres Rezept / anzeigen / bearbeiten / Hauptmenü
```

- `ask_recipe_name()` erlaubt `z` zum Abbrechen des gesamten Erfassungsvorgangs.
- Leere Namen und ungültige Portionszahlen/Mengen/Einheiten werden erneut abgefragt.
- `ask_ingredients()` liefert mindestens eine Zutat; die Schleife läuft bis zur Antwort `n`.
- `select_allergies()` verhindert doppelte Allergieeinträge und beendet die Auswahl mit `fertig`, auch ohne Auswahl.
- Nach erfolgreicher Erfassung werden `id`, `favorite = False` und die ausgewählten `allergies` gespeichert.
- Die Erfolgsausgabe ist als lesbarer Rezepttext und nicht als Python-Dictionary gestaltet.

### 7.4 Ablauf: JSON-Rezept importieren (US02/US09)

```text
Menüpunkt 2 → import_new_recipe()
   ↓
Pfad eingeben ["z": zurück]
   ↓
storage.import_recipe(path)
   ├── Datei lesen / JSON parsen
   └── validate_import_recipe()
           ↓ ungültig: Meldung, keine Speicherung
           ↓ gültig
   Rezeptfelder übernehmen → eigene ID vergeben
   ↓
favorite = False, allergies = []
   ↓
recipes.append() → save_recipes()
   ↓
Erfolgsmeldung → weiter importieren / anzeigen / Hauptmenü
```

Dateipfade werden vor dem Öffnen von umschliessenden Anführungszeichen und Leerzeichen bereinigt. Der Import akzeptiert nur den in Kapitel 3.2 beschriebenen Datensatz. Ungültige Importdateien ändern die vorhandene Rezeptdatei nicht.

### 7.5 Ablauf: Anzeigen, Bearbeiten und Löschen (US03–US05)

**Anzeigen:** `show_recipes()` ruft `select_recipe()` auf. Bei vorhandenen Rezepten wird eine nummerierte Liste angezeigt. Eine gültige Nummer führt zu `details_recipe()`, wo Portionen, Zutaten, Allergien und Favoritenstatus ausgegeben werden. Danach kann der Benutzer ein weiteres Rezept anzeigen, das Rezept bearbeiten, skalieren oder zum Hauptmenü zurückkehren.

**Bearbeiten:** `edit_recipe()` wählt ein Rezept und zeigt ein Bearbeitungsmenü. Zur Verfügung stehen Rezeptname, Portionszahl, Zutaten hinzufügen/entfernen, einzelne Zutatenfelder ändern, Allergien neu auswählen sowie Favoritenstatus ändern. Die jeweilige Änderungsfunktion ruft `save_recipes()` auf. Die letzte verbleibende Zutat darf nicht entfernt werden. Nach Änderungen wird eine weitere Aktion angeboten.

**Löschen:** `delete_recipe()` fragt vor dem Entfernen mit `j/n` nach. Erst bei `j` wird der Eintrag mit `pop(index)` aus der Liste entfernt und mit `save_recipes()` persistiert. `n` bricht den Löschvorgang ohne Datenänderung ab.

### 7.6 Ablauf: Mengen skalieren (US06)

`scale_recipe(recipe, new_portions)` überprüft zuerst die neue Portionszahl. Danach wird der Skalierungsfaktor berechnet:

```python
factor = new_portions / old_portions
new_amount = ingredient["amount"] * factor
```

Für jede Zutat wird ein neues Dictionary erzeugt. Das Ergebnis ist eine Kopie des Rezepts mit neuer Portionszahl und neu berechneten Mengen. **Das Original in `data/recipes.json` wird dabei nicht verändert.** `scale_recipe_menu()` kann ein oder mehrere Rezepte auswählen und die skalierten Ergebnisse für eine gemeinsame Einkaufsliste weitergeben.

### 7.7 Ablauf: Einkaufsliste und PDF (US07)

```text
Menüpunkt 7 → shopping_list_menu()
   ↓
Ein oder mehrere Rezepte auswählen
   ↓
Neue Portionszahl pro Rezept eingeben
   ↓
create_shopping_list() → scale_recipe()
   ↓
combine_ingredients()
   ├── gleicher Zutatenname (ohne Gross-/Kleinschreibung)
   └── gleiche Einheit → Mengen addieren
   ↓
print_shopping_list() → Konsole
   ↓
create_shopping_list_pdf() → einkaufsliste.pdf
   ↓
Folgemenü
```

Alternativ können bereits über Menüpunkt 6 skalierte Rezepte an `shopping_list_menu(scaled_recipes)` übergeben werden. Mengen unterschiedlicher Einheiten werden nicht vermischt. Für jeden PDF-Export wird derselbe Dateiname verwendet.

### 7.8 Ablauf: Zutatenfilter und Allergiefilter (US08 und Zusatzfunktion)

**Zutatenfilter (`ingredient_filter()`):** Der Benutzer gibt beliebig viele Suchzutaten ein und beendet die Eingabe mit `fertig`; mindestens ein Suchbegriff ist nötig. `filter_by_ingredients()` durchsucht die Zutatennamen ohne Beachtung der Gross-/Kleinschreibung und nutzt eine **Teilzeichenfolgen-Suche**. Ein Rezept wird aufgenommen, sobald mindestens **einer** der Suchbegriffe in einem seiner Zutatennamen vorkommt (ODER-Verknüpfung). Die Treffer können anschliessend einzeln angezeigt werden.

**Allergiefilter (`allergies_filter()`):** Der Benutzer wählt mindestens einen Eintrag aus der nummerierten Allergieliste. `filter_by_allergies()` übernimmt nur Rezepte, bei denen keiner dieser Allergietexte in `recipe["allergies"]` vorkommt. Auch hier gibt es eine Trefferliste und die Möglichkeit, Rezepte anzuzeigen. Da die Daten manuell gepflegt werden, basiert das Ergebnis auf den tatsächlich gespeicherten Kennzeichnungen.

### 7.9 Ablauf: Favoriten (US11)

`edit_favorites()` bietet **Favoriten anzeigen** oder **Favoriten bearbeiten** an. `get_favorites()` sammelt alle Rezepte mit `favorite == True`. Zum Ändern zeigt `change_favorite_status()` die vorhandenen Rezepte und deren Status an, lässt über `ask_recipe_number()` eine **Listennummer** auswählen und fragt mit `ask_favorite_action()` nach `Hinzufügen` oder `Entfernen`. Danach wird der Wert von `favorite` angepasst und die vollständige Rezeptliste gespeichert. Das Bearbeitungsmenü eines einzelnen Rezepts kann den Status ebenfalls ändern.

### 7.10 Kontrollstrukturen und Fehlerbehandlung

| Python-Konzept | Anwendung im Projekt |
|---|---|
| `while` | Hauptmenü, Wiederholung fehlerhafter Eingaben, mehrere Zutaten/Rezepte/Allergien |
| `for` / `enumerate()` | Ausgabe von Listen, Zutatenberechnung, ID-Ermittlung, Filtern |
| `if` / `elif` / `else` | Menüsteuerung, Abbruchentscheidungen, Eingabeprüfungen |
| `try` / `except` | Konvertierung von Zahlen und Behandlung von Dateifehlern |
| `dict` / `list` | Rezepte, Zutaten, Optionsmenüs, Filterergebnisse |
| `return` / `None` | Trennung von Funktionen und Signalisierung ungültiger bzw. abgebrochener Schritte |



## 

