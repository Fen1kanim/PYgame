from funcs.printStats import printStats

def outputHome(localPos, stdin):
    if stdin == '1':
        print("\nU went work")
        localPos = 'work'
    elif stdin == '2':
        print("\nU went to the shop")
    elif stdin == '3':
        printStats("home")
    elif stdin == 'q':
        localPos = 'q'
    else:
        print("\ntry again")

    return localPos
