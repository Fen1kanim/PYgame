from funcs.printStats import printStats

def outputHome(stdin):
    if stdin == '1':
        print("U went work")
    elif stdin == '2':
        print("U went to the shop")
    elif stdin == '3':
        printStats("home")

def outputWork(stdin):
    if stdin == '1':
        print("you earned 10$")
    elif stdin == '2':
        print("U ate something")
    elif stdin == '3':
        print("you lose 1$")
    elif stdin == '4':
        printStats("work")
    else:
        print("try again")

def output(stdin, localPos):
    if localPos == "home":
        outputHome(stdin)
    elif localPos == "work":
        outputWork(stdin)
