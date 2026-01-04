from funcs.printStats import printStats

def outputWork(localPos, stdin, money):
    if stdin == '1':
        print("\nyou earned 10$")
        money["player"] += 10
    elif stdin == '2':
        print("\nU ate something")
    elif stdin == '3':
        print("\nyou lose 1$")
        localPos = 'home'
        money["player"] -= 1
    elif stdin == '4':
        printStats("work")
    else:
        print("\ntry again")
    return localPos
