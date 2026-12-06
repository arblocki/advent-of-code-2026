# Advent of code Year 2026 Day 5 solution
# Author = Drew Blocki
# Date = December 2026

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)

rawButtons = input.split()
buttons = [btn[1:-1] for btn in rawButtons]

def getOctalForm(val):
    exp = 0
    temp = val
    octal = 0
    while temp > 0:
        remainder = (temp % 8)
        octal += (remainder * pow(10, exp))
        temp = temp // 8
        exp += 1
    return octal        

def pressButton(val, btn):
    # print(f'\t\t\t\t\trunning {btn} on {val}')
    if btn == 'oct':
        return getOctalForm(val)
    elif btn == 'bksp':
        return val // 10
    elif btn.find('->') != -1:
        old, new = btn.split('->')
        return int(str(val).replace(old, new))
    elif btn[0] == '/':
        dividend = int(btn[1:])
        return val // dividend
    elif btn[0] == '*':
        return val * int(btn[1:])
    else:
        return int(str(val) + btn)

# maintain set of numbers we've reached
# optimization: memoize which combos we've already computed
#       i.e. val of 9, 1 more button press yields 6 values (I think just count would work? But we could store values as well)
memo = {}
started = set()

def calc(val, numPresses):
    # print(f'{'\t' * numPresses}calc({val}, {numPresses})')
    subset = set()
    if val in started:
        return subset
    started.add(val)
    for btn in buttons:
        newVal = pressButton(val, btn)
        if len(str(newVal)) <= 4:
            if newVal not in subset:
                # print(f'\t\t\t\tadding {newVal}')
                subset.add(newVal)
            recurseSet = calc(newVal, numPresses + 1)
            subset.update(recurseSet)
    memo[val] = len(subset)
    return subset

sys.setrecursionlimit(5000)

set = calc(0, 0)
print(sorted(list(set)))

sum = 0
for item in set:
    sum += item
print(sum)
    
# 35332647
