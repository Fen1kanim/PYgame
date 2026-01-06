from funcs.printStats import printStats

def outputHome(hunger, localPos, stdin):
    if stdin == '1':
        print("\nU went work")
        hunger -= 5
        localPos = 'work'
    elif stdin == '2':
        print("\nU went to the shop")
    elif stdin == '3':
        printStats(hunger, localPos)
    elif stdin == 'q':
        localPos = 'q'
    else:
        print("\ntry again")

    return hunger, localPos
