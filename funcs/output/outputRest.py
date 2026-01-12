from funcs.printStats import printStats

def outputRest(hunger, localPos, stdin, money):
    if stdin == '1':
        print("u ate spaghetti\n")
        hunger += 50
        money["player"] -= 500
    if stdin == '2':
        print("U ate some pizza\n")
        hunger += 25
        money["player"] -= 250
    elif stdin == '3':
        print("U ate some breakfast\n")
        hunger += 12
        money["player"] -= 125
    elif stdin == '4':
        print("U ate a snack\n")
        hunger += 5
        money["player"] -= 50
    elif stdin == '5':
        printStats(hunger, localPos)
    elif stdin == '6':
        localPos = 'home'
        hunger -= 5

    return hunger, localPos
