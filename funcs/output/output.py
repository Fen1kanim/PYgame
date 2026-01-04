from funcs.printStats import printStats
from funcs.menu import *
from funcs.output.outputHome import outputHome
from funcs.output.outputWork import outputWork
import json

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
