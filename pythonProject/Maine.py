import time
import datetime
true_password = 'Vlad777'
user = input('Entré le code: ')
while user != true_password:
    print('le code est invalidé')
    user = input('Entré le code: ')
else:
    print('Entré accépté')


def command_list():
    print('1 - savoir l`heure')
    print('2 - savoir la date')
    print('3 - le jeu trouve le numero')
    print('4 - le jeu pile ou face')
    print('5 - le jeu feuille cailloux cisaux')
    print('6 - ou la calculatrice')
    print('7 - stop all')
    print('8 - table de multiplication')
    print('9 - ajouter une note ')
    print('10 - fake password')
    print('11 - questionnaire (les question son toujour les même)')

while True:
    name = 'Vlad'
    print(f'Salut {name}.Comment pourrai-je vous aider?')
    command_list()
    answer = int(input('Comment pouraige vous aidez:'))
    if answer == 1:
        date_time = datetime.datetime.now()
        print('Il est:', date_time.time())
    if answer == 2:
        date_time = datetime.datetime.now()
        print('On est le:', date_time.date())
    if answer == 3:
        import random

        number = random.randint(1, 100)
        life = 10
        while True:
            guess = int(input('Trouve le nombre de 1 à 100'))
            if guess < number:
                print('trop petit essaie encore')
                life -= 1
            elif guess > number:
                print('trop Grand essaie encore')
                life -= 1
            else:
                print('Bravo tu es le mailleur')
                break
            if life == 0:
                print('GAME OVER')
                break
    if answer == 4:
        import random
        import time

        print('bonjour dans le pile ou face')
        print('choisissez un des choix: \n 1 - Face \n 2 - pile')
        user = int(input('votre choix(1 ou 2):'))
        time.sleep(1)
        bot = random.randint(1, 2)
        if user == bot:
            print('Tu as gagné:)')
        else:
            print('Tu as Perdu:(')
    if answer == 5:
        import random

        list = ['Камень', 'ножницы', 'бумага']
        print('bonjour dans le feuille caillou ciseau')
        print('choisissez un des trois choix:')
        print(f'1 - {list[0]} \n 2 - {list[1]} \n 3 - {list[2]}')
        user = int(input('quel est votre choix numero 1 2 ou 3:'))
        user = list[user - 1]
        print('votre choix ' + user)
        time.sleep(1)
        bot = random.randint(1, 3)
        bot = list[bot - 1]
        print('reponse du bot est ' + bot)
        time.sleep(1)
        if user == bot:
            print('égalité.')
        elif (user == 'Камень' and bot == 'ножницы') or (user == 'ножницы' and bot == 'бумага') or (
                user == 'бумага' and bot == 'Камень'):
            print('Tu as Gagne :)')
        else:
            print('Tu as Perdu :(')
    if answer == 6:
        num = int(input("Quel numero veux tu calculer?"))
        num2 = int(input("quel est le deuxieme"))
        num3 = int(input("quel est le troisieme"))
        print(num+num2+num3)
        print(num*num2*num3)
        print(num/num2/num3)
        print(num-num2-num3)
    if answer == 7:
        break
    if answer == 8:
        for i in range(1, 10, ):
            for i2 in range(1, 100, ):
                print(f'{i} * {i2} = {i * i2}')
            print('_________________________')
    if answer == 9:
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
    if answer == 10:
        import json


        def save_password(login, password):
            with open("password.jason", "w") as file:
                json.dump(login, file)
                json.dump(password, file)


        login = input("enter the login")
        password = input("enter the password:")
        save_password(login, password)
    if answer == 11:
        questions = {
            "Как называется самая высокая горная вершина Земли?": {
                'A': 'Маунт-Эверест',
                'B': 'Канченджанга',
                'C': 'Килиманджаро',
                'D': 'Макалу'
            },
            "Какая столица Нидерландов?": {
                'A': 'Амстердам',
                'B': 'Гаага',
                'C': 'Утрехт',
                'D': 'Роттердам'
            },
            "Кто написал роман 'Война и мир'?": {
                'A': 'Александр Пушкин',
                'B': 'Лев Толстой',
                'C': 'Иван Тургенев',
                'D': 'Фёдор Достоевский'},
            "Qui a créé la première pizza?": {
                'A': 'Francesco Totti',
                'B': 'Leonardo Da vinci',
                'C': 'Francesco Bagnaia',
                'D': 'Raffaele Esposito'
            }
        }

        correct_answers = {
            "Как называется самая высокая горная вершина Земли?": "A",
            "Какая столица Нидерландов?": "A",
            "Кто написал роман 'Война и мир'?": "B",
            "Qui a créé la première pizza?": "D"
        }
        money = 0
        lvl = 1
        for question, answers in questions.items():
            print(question)
            for num, ans in answers.items():
                print(f'{num}:{ans}')
            answer = input('ta reponse')
            if answer == correct_answers[question]:
                print('reponse juste')
                money += 100000 * lvl
                print(f'gagner : {money}')
            else:
                print('mauvaise reponse')
                break
            lvl += 1
    time.sleep(5)