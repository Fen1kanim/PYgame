from funcs.printStats import printStats

def outputWork(hunger, localPos, stdin, money):
    if stdin == '1':
        print("\nyou earned 10$")
        money["player"] += 10
        hunger -= 10
    elif stdin == '2':
        print("\nyou lose 1$")
        hunger -= 5
        localPos = 'home'
        money["player"] -= 1
    elif stdin == '3':
        printStats(hunger, localPos)
    else:
        print("\ntry again")
    return hunger, localPos
