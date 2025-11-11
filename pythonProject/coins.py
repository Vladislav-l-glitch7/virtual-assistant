import random
import time
print('bonjour dans le pile ou face')
print('choisicé un des choix: \n 1 - Face \n 2 - pile')
user = int(input('votre choix(1 ou 2):'))
time.sleep(1)
bot = random.randint(1, 2)
if user == bot:
    print('Tu as gagné:)')
else:
    print('Tu as Perdu:(')