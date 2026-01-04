import json

def printStats():
    with open('./stats/money.json', 'r') as js:
        PlMoney = json.load(js)

    stats = {'Money': PlMoney["player"]}
    for key in stats.keys():
        print(f"{key}: {stats[key]}")

def menu(localPos): 
    printStats()
    print(f"u r: {localPos}")

if __name__ == "__main__":
    localPos = "home"

menu(localPos)
