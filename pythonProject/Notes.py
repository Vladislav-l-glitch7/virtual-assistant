import json


def delete_note(title):
    if title in notes.keys():
        del notes[title]
        print(f'note  {title} suprimé')
    else:
        print('la note n`existe pas')
notes = dict()

def add_note(title, text):
    global notes
    notes[title] = text
    print("la note a ete ajouter!")
def diplay_notes():
    update_notes()
    if len(notes) == 0:
        print("Il y a toujour pas de note")
    else:
        for title, text in notes.items():
            print(f"{title}: {text}")
def save_notes():
    with open("notes.json", "w") as file:
        json.dump(notes, file)
def update_notes():
    global notes
    with open("notes.json", "r") as file:
        notes = json.load(file)
def main():
    while True:
        print("1. rajouter une note")
        print("2. Regarder toutes les notes")
        print("3. supprimer une note")
        print("4. sortir")
        choice = input("choisis ton action:")
        if choice == "1":
            note_title = input("Ecris le nom de la note:")
            note_text = input("ecris se qu`il y auras dans la note:")
            add_note(note_title, note_text)
            save_notes()
        elif choice == "2":
            diplay_notes()
        elif choice == "3":
            update_notes()
            for title in notes.keys():
                print(title)
            title_to_del = input('ecrivé le nom de la notes que vous vouler suprimé:')
            delete_note(title_to_del)
            save_notes()
        elif choice == "4":
            break
        else:
            print("reponse incorect. ressayer.")
main()