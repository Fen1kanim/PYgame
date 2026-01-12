def menuHome():
    stdin = input('''1) Go work
2) Go restouront
3) print stats
q) quit

choose something(123): ''')

    return stdin

def menuWork():
    stdin = input('''1) Work
2) go home
3) print stats\n
choose something(123): ''')

    return stdin

def menuRest():
    stdin = input('''1) Eat spagheti 500$
2) Eat pizza 250$
3) Eat eng. breakfast 125$
4) Eat snack 50$
5) print stats
6) go home\n
choose something(1234): ''')

    return stdin
