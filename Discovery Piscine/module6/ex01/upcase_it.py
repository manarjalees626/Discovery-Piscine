#!/usr/bin/env python3

import sys                  #لاستخدام sys.argv.

if len(sys.argv) == 2:
    print(sys.argv[1].upper())
else:
    print("none")