# Advent of code Year 2026 Day 11 solution
# Author = Drew Blocki
# Date = December 2026

import copy
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)
lines = input.splitlines()

ITEM_NUMBER = 2026

def parseInstruction(instruction):
    instr = instruction[6:]
    operation, condition = '', None
    if ' if ' in instr:
        operation, condition = instr.split(' if ')
    else:
        operation = instr
    first, second = '', ''
    if '+' in operation:
        first, second = operation.split(' + ')
    elif '-' in operation:
        first, second = operation.split(' - ')
    return operation, condition, first, second

def processInput(start):
    acc = start
    for line in lines:
        # print(line)
        operation, condition, first, second = parseInstruction(line)
        
        conditionRes = True
        if condition:
            if '<' in condition:
                conditionRes = (acc < int(condition.split(' < ')[1]))
            elif '>' in condition:
                conditionRes = (acc > int(condition.split(' > ')[1]))
            else:
                print(f'invalid condition: {condition}')
                assert(False)
        
        if not conditionRes:
            # print(f'\tcondition didn\'t pass')
            continue 

        newVal = None
        if '+' in operation:
            newVal = acc + int(second)
        elif '-' in operation:
            newVal = int(first) - acc
        
        # print(f'\tsetting acc {acc} to {newVal}')
        acc = newVal

    return acc

def part1():
    acc = processInput(ITEM_NUMBER)
    print(acc)

def applyOperation(ranges, operation, first, second):
    newRanges = [] # copy.deepcopy(ranges)
    for range in ranges:
        start, end = range
        if '+' in operation:
            newRanges.append((start - int(second), end - int(second)))
        else:
            newRanges.append((int(first) - end, int(first) - start))
    return newRanges

def filterNewRanges(ranges, condition):
    greaterThan = None
    numStr = None
    if '<' in condition:
        greaterThan = False
        _, numStr = condition.split(' < ')
    else:
        greaterThan = True
        _, numStr = condition.split(' > ')
    num = int(numStr)
    for index, range in enumerate(ranges):
        start, end = range
        if greaterThan and num >= start and num < end:
            ranges[index] = (num+1, end)
        elif not greaterThan and num > start and num <= end:
            ranges[index] = (start, num-1)
            
def filterOldRanges(ranges, condition):
    greaterThan = None
    numStr = None
    if '<' in condition:
        greaterThan = False
        _, numStr = condition.split(' < ')
    else:
        greaterThan = True
        _, numStr = condition.split(' > ')
    num = int(numStr)
    for index, range in enumerate(ranges):
        start, end = range
        if greaterThan and num >= start and num < end:
            ranges[index] = (start, num)
        elif not greaterThan and num > start and num <= end:
            ranges[index] = (num, end)

def inRanges():
    pass

def combineRanges(ranges):
    out = []
    for start, end in sorted(r for r in ranges if r[0] <= r[1]):
        if out and start <= out[-1][1] + 1:
            out[-1] = (out[-1][0], max(out[-1][1], end))
        else:
            out.append((start, end))
    return out

def clip(ranges, lo=None, hi=None):
    out = []
    for s, e in ranges:
        s2 = s if lo is None else max(s, lo)
        e2 = e if hi is None else min(e, hi)
        if s2 <= e2:
            out.append((s2, e2))
    return out

def determineInputRanges():
    ranges = [(2026, 2026)]
    for i in range(len(lines)-1, -1, -1):
        operation, condition, first, second = parseInstruction(lines[i])
        pre = applyOperation(ranges, operation, first, second)
        if not condition:
            ranges = pre
        else:
            if '<' in condition:
                y = int(condition.split(' < ')[1])
                ran, skipped = clip(pre, hi=y-1), clip(ranges, lo=y)
            else:
                y = int(condition.split(' > ')[1])
                ran, skipped = clip(pre, lo=y+1), clip(ranges, hi=y)
            ranges = ran + skipped
        ranges = combineRanges(ranges)
    return ranges

def part2():
    ranges = determineInputRanges()
    print(sum(end - start + 1 for start, end in ranges))

part2()
