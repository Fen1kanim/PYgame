import json
from funcs import *

if __name__ == "__main__":
    hunger = 100
    localPos = "home"

while True:
    hunger, localPos = output(hunger, localPos)

    if localPos == 'q':
        break
    
    if hunger > 100:
        hunger = 100

    if localPos == 'd':
        print("U DIED")
        break
