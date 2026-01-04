import json
from funcs import *

if __name__ == "__main__":
    localPos = "home"
while True:
    localPos = output(localPos)

    if localPos == 'q':
        break
