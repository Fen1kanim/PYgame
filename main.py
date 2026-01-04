import json
from funcs import *

if __name__ == "__main__":
    with open('./stats/sleep.json', 'r') as js:
        sleep = json.load(js)
    sleep["player"] = 100
    with open('./stats/sleep.json', 'w') as js:
        json.dump(sleep, js, indent = 4)

    localPos = "home"

while True:
    localPos = output(localPos)

    if localPos == 'q':
        break
