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
    "Кто написал роман 'Война и мир'?":{
                                'A': 'Александр Пушкин',
                                'B': 'Лев Толстой',
                                'C': 'Иван Тургенев',
                                'D': 'Фёдор Достоевский'},
    "Qui a créé la première pizza?":{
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