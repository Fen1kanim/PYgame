import json

def printStats(hunger, localPos):
    with open('./stats/money.json', 'r') as js:
        PlMoney = json.load(js)

    print()
    stats = {'Money': PlMoney["player"],
             'Hunger': hunger}
    for key in stats.keys():
        print(f"{key}: {stats[key]}")
    print(f"you are at: {localPos}\n")
