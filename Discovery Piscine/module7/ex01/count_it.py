#!/usr/bin/env python3
import sys

params = sys.argv[1:]

if len(params) == 0:
    print("none")
else:
    print(f"parameters: {len(params)}") # how many parameters were passed to the script
    for param in params:
        print(f"{param}: {len(param)}") # how many characters are in each parameter