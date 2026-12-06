# Advent of code Year 2026 Day 3 solution
# Author = Drew Blocki
# Date = December 2026

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)

map = input.splitlines()
yLen = len(map)
xLen = len(map[0])

def isTree(x, y):
    if x >= xLen or y >= yLen:
        return False
    if x < 0 or y < 0:
        return False
    return map[y][x] == '#'

total = 0
for x in range(xLen - 1):
    for y in range(yLen - 1):
        if not isTree(x, y):
            continue
        distRange = min(xLen, yLen)
        for dist in range(1, distRange):
            for complement in range(dist):
                aDist, bDist = dist - complement, complement
                if isTree(x + aDist, y + bDist) and \
                    isTree(x + aDist - bDist, y + aDist + bDist) and \
                    isTree(x - bDist, y + aDist):
                    total += 1

print(total)        
