from funcs.printStats import printStats
from funcs.menu import *
from funcs.output.outputHome import outputHome
from funcs.output.outputWork import outputWork
import json

def isDead(localPos, hunger):
    if hunger <= 0:
        localPos = 'd'
    else:
        localPos = localPos
    return localPos

def output(hunger, localPos):
    with open('./stats/money.json', 'r') as js:
        money = json.load(js)

    if localPos == "home":
        hunger, localPos = outputHome(hunger, localPos, menuHome())
    elif localPos == "work":
        hunger, localPos = outputWork(hunger, localPos, menuWork(), money)
    with open('./stats/money.json', 'w') as js:
        money = json.dump(money, js, indent = 4)

    localPos = isDead(localPos, hunger)

    return hunger, localPos
