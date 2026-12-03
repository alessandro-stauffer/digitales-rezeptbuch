import json
from validation import validate_import_recipe


def save_recipes(recipes):
    with open("data/recipes.json", "w", encoding="utf-8") as file:
        json.dump(recipes, file, ensure_ascii=False, indent=4)


def load_recipes():
    try:
        with open("data/recipes.json", "r", encoding="utf-8") as file:
            recipes = json.load(file)
    except FileNotFoundError:
        recipes = []
    except json.JSONDecodeError:
        print("Fehler: Die Rezeptdatei enthält ungültiges JSON.")
        raise

    return recipes

# Funktion wurde aufgrund des Feedbacks von Dr. Härer
# während der Prüfung der User Stories erstellt.
def import_recipe(file_path):
    file_path = file_path.strip().strip('"').strip("'") # wenn man Pfad kopiert werden hinten und vorne Gänsefusschen und Leerzeichen entfernt
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            recipe = json.load(file)
        if not validate_import_recipe(recipe):
            print("Das Rezept enthält ungültige Daten.")
            return None
    # eine Unterart von OSError --> FileNotFoundError zuerst damit dieses print Statement auftritt und nicht das von OSError
    except FileNotFoundError:
        print("Die Datei wurde nicht gefunden.")
        return None
    except PermissionError:
        print("Kein Zugriff auf die Datei. Prüfe, ob du eine Datei (keinen Ordner) angegeben hast.")
        return None
    except OSError:
        print("Der Dateipfad ist ungültig.")
        return None
    except UnicodeDecodeError:
        print("Die Datei ist keine gültige Textdatei. Bitte wähle eine .json-Datei.")
        return None
    except json.JSONDecodeError:
        print("Die Importdatei ist beschädigt.")
        return None

    return recipe