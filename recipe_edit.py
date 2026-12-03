from storage import load_recipes
from storage import save_recipes
from recipe_display import select_recipe
from recipe_features import user_input2_favorites
from recipe_features import ask_recipe_allergies
from recipe_input import ask_ingredients, ask_portions, ask_ingredient_amount, ask_ingredient_name, ask_ingredient_unit, ask_recipe_name
from navigation import clear_screen, choose_next_action


# erste Menüauswahl anzeigen
def print_edit_menu(edit):
    print(f'\n=== Rezept "{edit['name']}" bearbeiten ===')
    print(f'1. Rezeptname ändern [{edit['name']}]' )
    print(f'2. Portionen ändern [{edit['portions']}]')

    print('\n3. Zutaten hinzufügen')
    print('4. Zutaten entfernen')

    print('\n5. Zutaten ändern:')
    for ingredient in edit['ingredients']:
        print(f'- {ingredient['name']}: {ingredient['amount']:g} {ingredient['unit']}')
            
    print('\n6. Allergien ändern ', end = '')
    if not edit['allergies']:
        print('[keine erfasst]')
    else:
        print(f'[{", ".join(edit["allergies"])}]')
            
    print('\n7. Favorit ', end='')
    if edit['favorite'] == True:
        print('[ja]')
    else: 
        print('[nein]')
            
    print('\n8. zurück zur Rezeptliste')
    print('9. zurück zum Hauptmenü')


# Rezeptname ändern (1.)
def change_recipe_name(edit, index):

    name = ask_recipe_name()

    if name is None:
        return None
    edit['name'] = name

    recipes = load_recipes()
    recipes[index] = edit
    save_recipes(recipes)
    print('\n--- Rezeptname erfolgreich aktualisiert ---\n')


# Portionen ändern (2.)
def change_portions(edit, index):
    edit['portions'] = ask_portions()

    recipes = load_recipes()
    recipes[index] = edit
    save_recipes(recipes)
    print('\n--- Portionen erfolgreich aktualisiert ---\n')


# Zutaten hinzufügen (3.)
def add_ingredients(edit, index):
    edit['ingredients'] = edit['ingredients'] + ask_ingredients()

    recipes = load_recipes()
    recipes[index] = edit
    save_recipes(recipes)
    print('\n--- Zutaten erfolgreich hinzugefügt ---')


# Zutaten entfernen (4.)
def remove_ingredient(edit, index):
    print(f'\n=== Zutaten "{edit['name']}" entfernen ===')
    for no, ingredients in enumerate(edit['ingredients']):
        print(f'{no+1}. [{ingredients['name']} {ingredients['amount']} {ingredients['unit']}]')

    deleted = False
                
    while True:
        number = input('\nWähle die Zeilennummer, die du entfernen willst (oder wähle "z" für zurück): ').lower().strip()
        if number == "z":
            break
                    
        if number .isdigit():
            number = int(number)-1
                        
            if 0 <= number < len(edit['ingredients']):     

                selected_ingredient = edit['ingredients'][number]
                row = input(f'"{selected_ingredient['name']} {selected_ingredient['amount']} {selected_ingredient['unit']}" wirklich löschen? (j/n): ').lower().strip()
                while row not in ("j", "n"):
                    row = input('Ungültige Eingabe! Wähle J oder N: ').lower().strip()

                if row == "n":
                    break

                elif row == "j":
                    if len(edit['ingredients']) == 1:
                        print("Die letzte Zutat darf nicht gelöscht werden.")
                        continue

                    delete = edit['ingredients'].pop(number)
                    print(f'\n--- "{delete['name']} {delete['amount']} {delete['unit']}" erfolgreich entfernt ---\n')

                    recipes = load_recipes()
                    recipes[index] = edit
                    save_recipes(recipes)
                    deleted = True 

                break         

            else: 
                print('Eingabe ungültig! Siehe Zutatenliste und gib die Zahl der gewünschten Zeile ohne Punkt ein.')
        else:
            print('Eingabe ungültig! Siehe Zutatenliste und gib die Zahl der gewünschten Zeile ohne Punkt ein.')
                                          
    return deleted


# Zuataten ändern (5.)
def change_ingredient(edit, index):
    print(f'\n=== Zutaten "{edit['name']}" ändern ===')
    for no, ingredients in enumerate(edit['ingredients']):
        print(f'{no+1}. {ingredients['name']} {ingredients['amount']} {ingredients['unit']}')

    changed = False

    number = input('\nWähle die Zeilennummer, die du ändern willst (oder wähle "z" für zurück): ').lower().strip()
    if number == "z":
        return False     # vorher: break (verlässt das Bearbeitungsmenu)
                        
    if number.isdigit():
        number = int(number)-1
                            
        if 0 <= number < len(edit['ingredients']):  

            row = edit['ingredients'][number] 

            changed = edit_ingredient_details(edit, index, row) #frageeeeen weil unsicher

        else:
            print('Eingabe ungültig! Siehe Zutatenliste und gib die Zahl der gewünschten Zeile ohne Punkt ein.')
    else:
        print('Eingabe ungültig! Siehe Zutatenliste und gib die Zahl der gewünschten Zeile ohne Punkt ein.')

    return changed


# Zutaten eines Rezepts ändern und Navigationsmenü dazu (5.)
def edit_ingredient_details(edit, index, row):

    while True:

        print(f'\n=== Zutatenangaben bearbeiten ===')
        print(f'1. Zutatenname [{row['name']}]' )
        print(f'2. Zutatenmenge [{row['amount']}]')   
        print(f'3. Einheit [{row['unit']}]') 

        x = input('\nWähle die Angabe, die du ändern willst (oder wähle "z" für zurück): ').lower().strip()

        if x == "z":
            return False #geht zurück ins Bearbeitungsmenü

        if x == "1" or x == "1.":
            row['name'] = ask_ingredient_name()
            print(f'Gespeicherte Änderung: {row['name']}')

        elif x == "2" or x == "2.":
            row['amount'] = ask_ingredient_amount()
            print(f'Gespeicherte Änderung: [{row['name']} {row['amount']}]')  

        elif x == "3" or x == "3.":        
            row['unit']= ask_ingredient_unit()
            print(f'Gespeicherte Änderung: [{row['name']} {row['amount']} {row['unit']}]') 

        else:
            print('Eingabe ungültig! Wähle 1, 2, 3 oder z.')
            continue
                                        
        print('\n--- Zutat erfolgreich aktualisiert ---\n')

        recipes = load_recipes()
        recipes[index] = edit
        save_recipes(recipes)

        again = input('Möchtest du noch eine andere Angabe dieser Zutat ändern? (j/n): ').lower().strip()
        while again not in ("j", "n"):
            again = input('Ungültige Eingabe! Wähle J oder N: ').lower().strip()

        if again == "n":
            again2 = input('Möchtest du noch eine andere Angabe dieses Rezepts ändern? (j/n): ').lower().strip()
            while again2 not in ("j", "n"):
                again2 = input('Ungültige Eingabe! Wähle J oder N: ').lower().strip()

            if again2 == "j":
                return False        #damits zurück ins Bearbeitungsmenü geht
            return True     #es geht weiter zur nächsten Frage


# Allergien ändern (6.)
def change_allergies(edit, index):
    edit['allergies'] = ask_recipe_allergies()       

    recipes = load_recipes()
    recipes[index] = edit
    save_recipes(recipes)
    print('\n--- Allergien erfolgreich aktualisiert ---\n')
            

# Favorit ändern (7.)
def change_favorit(edit, index):      
    # Update Anpassung neue Version favorites
    user_input2 = user_input2_favorites()
    if user_input2 == "1" or user_input2 == "1.":
        edit["favorite"] = True
        print('\n--- Favorit erfolgreich aktualisiert ---\n')
                    
                
    elif user_input2 == "2" or user_input2 == "2.":
        edit["favorite"] = False
        print('\n--- Favorit erfolgreich aktualisiert ---\n')

    recipes = load_recipes()
    recipes[index] = edit
    save_recipes(recipes)


# Nach dem Bearbeiten: Was möchtest du als Nächstes tun?
def ask_next_action(index):
    choice = choose_next_action({
        "1": "Weiteres Rezept bearbeiten",
        "2": "Bearbeitetes Rezept anzeigen",
        "3": "Zurück zum Hauptmenü"
    })

    if choice == "2":
        from recipe_display import details_recipe
        clear_screen()
        details_recipe(load_recipes()[index])

        choice = choose_next_action({
            "1": "Weiteres Rezept bearbeiten",
            "2": "Zurück zum Hauptmenü"
        })

        if choice == "2":
            clear_screen()
            return True     #vorher: nur return (zurück zum Hauptmenü)

    if choice == "3":
        clear_screen()
        return True     #vorher: nur return (zurück zum Hauptmenü)

    return False


def edit_recipe(selected_index=None):
    while True:
        clear_screen()

        if selected_index is None:
            edit, index = select_recipe()
        else:
            index = selected_index
            edit = load_recipes()[index]
            selected_index = None

        if not edit:
            return 

        clear_screen()

        print_edit_menu(edit)

        # Schleife für Menünavigation
        while True:
        
            select = input('\nWähle anhand der Nummer was du bearbeiten möchtest: ').strip().lower()
        
            if select == "1" or select == "1.":
                change_recipe_name(edit, index)
                break

            elif select == "2" or select == "2.":
                change_portions(edit, index)
                break

            elif select == "3" or select == "3.":
                add_ingredients(edit, index)
                break

            elif select == "4" or select == "4.":
                deleted = remove_ingredient(edit, index)
                if deleted:
                    break

                clear_screen()
                print_edit_menu(edit)
                continue

            elif select == "5" or select == "5.":
                changed = change_ingredient(edit, index)
                if changed:
                    break

                clear_screen()
                print_edit_menu(edit)
                continue
              
            elif select == "6" or select == "6.":
                change_allergies(edit, index)
                break
            
            elif select == "7" or select == "7.":        
                change_favorit(edit, index)
                break
                            
            elif select == "8" or select == "8.":
                break 

            elif select == "9" or select == "9.":
                clear_screen()
                return

            print('\nEingabe ungültig! (gib eine Zahl zwischen 1-9 ein)' )
           

        if select in ("8", "8."):
            continue

        if ask_next_action(index):
            return