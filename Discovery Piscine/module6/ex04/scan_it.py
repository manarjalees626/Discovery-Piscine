#!/usr/bin/env python3

import sys

if len(sys.argv)-1 == 2:
    word = sys.argv[1]
    text = sys.argv[2]
    count = text.count(word)

    if count > 0:
        print(count)
    else:
        print("none")
else:
    print("none")