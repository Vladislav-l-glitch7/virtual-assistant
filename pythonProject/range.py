import random
import time
actions = [
    "Je hack le FBI",
     "Download Secret of FBI," ,
     "Acces Refusde",
     "Trying again"]
for action in actions:
    print(action + random.choice(["+","-"]))
    time.sleep(random.randint(1, 2))