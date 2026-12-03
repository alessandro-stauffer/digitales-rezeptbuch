from storage import load_recipes
from storage import save_recipes
from navigation import clear_screen, choose_next_action
from recipe_display import details_recipe

ALLERGIES = ["Gluten", "Laktose", "Nüsse", "Eier", "Soja", "Sesam", "Krebstiere", "Weichtiere", "Fische"]

# alle möglichen Allergien nummeriert anzeigen
def print_allergies():
    number = 1
    for allergy in ALLERGIES:
        print(f"{number}. {allergy}")
        number += 1


# Allergien mit Hilfe der Nummern auswählen
def select_allergies():
    selected_allergies = []

    valid_input = [str(x) for x in range(1, len(ALLERGIES)+1)]

    while True:
        user_input = input(f"\nAllergie auswählen (1-{len(ALLERGIES)} oder fertig): ").strip()

        if user_input.lower() == "fertig":
            return selected_allergies
        
        elif user_input == "":
            print("Bitte gib eine Nummer ein.")

        elif user_input not in valid_input:
            print(f"Ungültige Eingabe! Bitte eine Nummer zwischen 1 und {len(ALLERGIES)} eingeben.")
        
        else:
            allergy = ALLERGIES[int(user_input) - 1]
            if allergy in selected_allergies:
                print(f"{allergy} ist bereits in der Liste vorhanden.")

            else:
                selected_allergies.append(allergy)
                print(f"{allergy} wurde hinzugefügt.")


# Allergien eines Rezepts erfassen
def ask_recipe_allergies():
    print("\nGib an, welche Allergien von diesem Rezept betroffen sind: ")
    print_allergies()
    return select_allergies()


# Zutaten auswählen für die Filterfunktion
def input_ingredients():
    stored_ingredients = []

    while True:
        user_input = input("Gib die Zutaten ein, nach welchen du suchst. Wenn du fertig bist, bitte mit 'fertig' antworten: ")
        user_input = user_input.strip().lower()

        if user_input == "fertig":
            if len(stored_ingredients) > 0:
                return stored_ingredients
            print("Bitte gib mind. eine Zutat ein. ") #wenn user fertig schreibt, obwohl noch keine Zutat der Liste beigefügt wurde
        
        elif user_input == "":
            print("Bitte gib eine Zutat mit mind. einen Buchstaben ein. ")
        
        else:
            stored_ingredients.append(user_input)
            print(f"{user_input.capitalize()} wurde hinzugefügt.")


# filtert nach angegebenen Zutaten
# gibt alle Rezepte an die mind. eine der angegebenen Zutaten enthält
def filter_by_ingredients():
    recipes = load_recipes()
    searched_ingredients = input_ingredients()
    filtered_recipes = []

    for recipe in recipes:
        ingredient_names = []
        for ingredient in recipe["ingredients"]:
            ingredient_names.append(ingredient["name"].lower())

        recipe_fits = False
        for searched in searched_ingredients:
            for name in ingredient_names:
                if searched in name:
                    recipe_fits = True

        if recipe_fits:
            filtered_recipes.append(recipe)

    return filtered_recipes


# Menüpunkt 8 und zeigt gefilterte Rezepte an
def ingredient_filter():
    while True:
        clear_screen()
        print('\n=== Nach Zutaten filtern ===\n')

        filtered_recipes = filter_by_ingredients()

        print()
        if filtered_recipes == []:
            print("Es wurden keine Rezepte gefunden.")
        else:
            print(f"Diese Rezepte enthalten mindestens eine deiner Zutaten: {', '.join([recipe['name'] for recipe in filtered_recipes])}")

        while True:
            options = {
                "1": "Nochmals nach Zutaten filtern"
            }

            for number, recipe in enumerate(filtered_recipes, start=2):
                options[str(number)] = f"Rezept anzeigen: {recipe['name']}"

            back_option = str(len(filtered_recipes) + 2)
            options[back_option] = "Zurück zum Hauptmenü"

            choice = choose_next_action(options)

            if choice == "1":
                break

            if choice == back_option:
                clear_screen()
                return filtered_recipes

            clear_screen()
            details_recipe(filtered_recipes[int(choice) - 2])


# fragt nach Allergien und gibt alle Rezepte zurück die keine angegebenen Allergien enthalten
def filter_by_allergies():
    print("Wähle die Allergien, nach denen du filtern möchtest: ")
    selected_allergies = select_allergies()
    while not selected_allergies:
        print("Bitte gib mind. eine Allergie ein.")
        selected_allergies = select_allergies()

    recipes = load_recipes()
    filtered_recipes = []

    for recipe in recipes:
        recipe_fits = True
        for allergy in selected_allergies:
            if allergy in recipe["allergies"]:
                recipe_fits = False
                break

        if recipe_fits == True:
            filtered_recipes.append(recipe)

    return filtered_recipes


# Menüpunkt und zeigt gefilterte Rezepte an
def allergies_filter():
    while True:
        clear_screen()
        print('\n=== Allergien ===\n')
        print_allergies()
        print()

        filtered_recipes = filter_by_allergies()

        if filtered_recipes == []:
            print("\nEs wurden keine Rezepte ohne diese Allergien gefunden.")
        else:
            print(f"\nDiese Rezepte enthalten keine deiner angegebenen Allergien: {', '.join([recipe['name'] for recipe in filtered_recipes])}")

        while True:
            options = {
                "1": "Nochmals nach Allergien filtern"
            }

            for number, recipe in enumerate(filtered_recipes, start=2):
                options[str(number)] = f"Rezept anzeigen: {recipe['name']}"

            back_option = str(len(filtered_recipes) + 2)
            options[back_option] = "Zurück zum Hauptmenü"

            choice = choose_next_action(options)

            if choice == "1":
                break

            if choice == back_option:
                clear_screen()
                return filtered_recipes

            clear_screen()
            details_recipe(filtered_recipes[int(choice) - 2])


# fragt nach User Input
# fragt nach Nummer um Favoriten zu bearbeiten
def ask_recipe_number():
    recipes = load_recipes()

    while True:
        number = input("Wähle anhand der Nummer welches Rezept du bearbeiten möchtest (oder wähle 'z' für zurück): ").strip().lower()
        if number == "z":
            return None
        if number.isdigit() and 1 <= int(number) <= len(recipes):
            return int(number) - 1
        print(f"Ungültige Eingabe! Bitte gib eine Nummer zwischen 1 und {len(recipes)} ein.")


# fragt nach User Input
# fragt ob Rezept von den Favoriten entfernt oder hinzugefügt werden soll
def user_input2_favorites(): #checkt nur user input2. Wenn ungültig wird wieder gefragt mithilfe while loop
    while True:
        print('\n=== Favoriten bearbeiten ===')
        print('1. Hinzufügen')
        print('2. Entfernen')
        user_input2 = input("\nWähle anhand der Nummer was du machen möchtest (oder wähle 'z' für zurück): ").strip().lower()

        if user_input2 in ("1", "1."):
            return "1"

        if user_input2 in ("2", "2."):
            return "2"

        if user_input2 == "z":
            return None
        
        print("Eingabe ist ungültig! Bitte überprüfe sie und versuche es noch einmal: ")


# sucht alle Favoriten und die Rezepte werden nummeriert angezeigt 
def get_favorites():
    recipes = load_recipes()
    favorite_recipes = []
    for recipe in recipes:
        if recipe["favorite"] == True:
            favorite_recipes.append(recipe)

    if favorite_recipes == []:
        print("Du hast keine Favoriten gespeichert. ")
    else:
        print(f"Diese Rezepte sind in deinen Favoriten: {', '.join([recipe['name'] for recipe in favorite_recipes])}")

    return favorite_recipes


# Favoriten anzeigen und Option zurück zu gehen
def show_favorites():
    favorite_recipes = get_favorites()

    if not favorite_recipes:
        return False

    options = {}
    for number, recipe in enumerate(favorite_recipes, start=1):
        options[str(number)] = f"Rezept anzeigen: {recipe['name']}"
    
    back_option = str(len(favorite_recipes) + 1)
    options[back_option] = "Zurück zum Hauptmenü"
    
    choice = choose_next_action(options)
    
    if choice == back_option:
        clear_screen()
        return True
    
    clear_screen()
    details_recipe(favorite_recipes[int(choice) - 1])
    return False


#Rezept auswählen und als Favorit hinzufügen oder entfernen
def change_favorite_status():
    recipes = load_recipes()

    if not recipes:
        print("Es sind noch keine Rezepte vorhanden.")
        return

    print()
    for number, recipe in enumerate(recipes, start=1):
        if recipe["favorite"]:
            status = True
        else:
            status = False
        print(f"{number}. {recipe['name']} (Favorit: {status})")
    print()

    while True:
        index = ask_recipe_number()
        if index is None:
            return None

        action = user_input2_favorites()
        if action is not None:
            break

    recipe = recipes[index]
    if action == "1":
        if recipe["favorite"] == True:
            print(f"{recipe['name']} ist bereits in deinen Favoriten.")
        elif recipe["favorite"] == False:
            recipe["favorite"] = True
            print(f"{recipe['name']} wurde zu den Favoriten hinzugefügt")
    elif action == "2":
        if recipe["favorite"] == False:
            print(f"{recipe['name']} ist schon nicht mehr in deinen Favoriten.")
        elif recipe["favorite"] == True:
            recipe["favorite"] = False
            print(f"{recipe['name']} wurde von den Favoriten entfernt")

    save_recipes(recipes)


# Menüpunkt Favoriten
def edit_favorites():
    while True:
        clear_screen()

        print('\n=== Favoriten ===')
        print('1. Favoriten anzeigen' )
        print('2. Favoriten bearbeiten')
            
        selection = input('\nWähle anhand der Nummer was du machen möchtest (oder wähle "z" für zurück): ').strip().lower()
        while selection not in ("1", "1.", "2", "2.", "z"):
            selection = input("Ungültige Eingabe! Wähle 1, 2 oder z: ").strip().lower()

        if selection == "z":
            clear_screen()
            return

        if selection in ("1", "1."):
            print()
            if show_favorites():
                return

        else:
            change_favorite_status()

        choice = choose_next_action({
            "1": "Nochmals Favoriten anzeigen oder bearbeiten",
            "2": "Zurück zum Hauptmenü"
        })

        if choice == "2":
            clear_screen()
            return