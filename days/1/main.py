# Advent of code Year 2026 Day 1 solution
# Author = Drew Blocki
# Date = December 2026

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input
from collections import defaultdict

input = get_input(__file__)

# priorityQueue might be better once we have a lot?
frequencyMap = defaultdict(int)

for line in input.splitlines():
    id = int(line)
    frequencyMap[id] += 1 

sortedFreqMap = sorted(frequencyMap.items(), key=lambda x: x[1])
p1res = sortedFreqMap[-1][0] * sortedFreqMap[-2][0] * sortedFreqMap[-3][0]

p2res = sortedFreqMap[0][0] * sortedFreqMap[1][0] * sortedFreqMap[2][0]

print(f'P1: {p1res}')
print(f'P2: {p2res}')
print()


