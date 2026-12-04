# Advent of code Year 2026 Day 2 solution
# Author = Drew Blocki
# Date = December 2026

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input
from collections import Counter

input = get_input(__file__)

map = 'roygbv'

def getDistance(curr, next):
    diff = next - curr
    distance = 0
    if diff < 1:
        distance = (diff + 6)
    else:
        distance = diff
    return distance

def part1():
    total = 0
    curr = 0

    for char in input:
        next = map.find(char)
        
        distance = getDistance(curr, next)
            
        # print(f'{map[curr]} -> {map[next]}: {distance}')
        
        total += distance
        curr = next

    print(total)    
    
def part2():
    count = Counter(input)
    total = 0
    curr = 0
    total += (count['r'] * 6)
    for charIndex in range(5, 0, -1):
        charCount = count[map[charIndex]]
        if charCount > 0:
            # add distance to travel to the next letter
            total += getDistance(curr, charIndex)
            curr = charIndex
            # add total distance of loops
            total += (charCount - 1) * 6
    print(total)

part2()