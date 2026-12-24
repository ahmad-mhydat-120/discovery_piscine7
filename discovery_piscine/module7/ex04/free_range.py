#!/usr/bin/env python3

import sys

if len(sys.argv) != 3:
    print("none")
else:
    try:
        first = int(sys.argv[1])
        second = int(sys.argv[2])
        if first < second:
            print(list(range(first, second + 1)))
        else:
            print("none")
    except ValueError:
        print("none")