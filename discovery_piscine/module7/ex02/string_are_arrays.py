#!/usr/bin/env python3

import sys

if len(sys.argv) != 2:
    print("none")
else:
    result = ""
    for letter in sys.argv[1]:
        if letter == "z":
            result = result + "z"
    if result == "":
        print("none")
    else:
        print(result)