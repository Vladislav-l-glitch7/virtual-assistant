
import random
import time
list = ['Камень','ножницы','бумага']
print('bonjour dans le feuille caillou ciseau')
print('choisisser un des trois choix:')
print(f'1 - {list[0]} /n 2 - {list[1]} /n 3 - {list[2]}')
user = int(input('quel est votre choix numero 1 2 ou 3:'))
user = list[user -1]
print('votre choix ' + user)
time.sleep(1)
bot = random.randint(1, 3)
bot = list[bot - 1]
print('reponse du bot est ' + bot)
time.sleep(1)
if user == bot:
    print('égalité.')
elif (user == 'Камень' and bot == 'ножницы')  or (user == 'ножницы' and bot == 'бумага')  or(user == 'бумага' and bot == 'Камень')  :
    print('Tu as Gagne :)')
else:
    print('Tu as Perdu :(')