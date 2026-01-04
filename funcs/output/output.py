from funcs.printStats import printStats
from funcs.menu import *
import json

def outputHome(localPos, stdin):
    if stdin == '1':
        print("U went work")
        localPos = 'work'
    elif stdin == '2':
        print("U went to the shop")
    elif stdin == '3':
        printStats("home")
    elif stdin == 'q':
        localPos = 'q'

    return localPos

def outputWork(localPos, stdin, money):
    if stdin == '1':
        print("you earned 10$")
        money["player"] += 10
    elif stdin == '2':
        print("U ate something")
    elif stdin == '3':
        print("you lose 1$")
        localPos = 'home'
        money["player"] -= 1
    elif stdin == '4':
        printStats("work")
    else:
        print("try again")
    return localPos

def output(localPos):
    with open('./stats/money.json', 'r') as js:
        money = json.load(js)

    if localPos == "home":
        localPos = outputHome(localPos, menuHome())
    elif localPos == "work":
        localPos = outputWork(localPos, menuWork(), money)
    with open('./stats/money.json', 'w') as js:
        money = json.dump(money, js, indent = 4)

    return localPos
