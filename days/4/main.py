# Advent of code Year 2026 Day 4 solution
# Author = Drew Blocki
# Date = December 2026

from curses import window
import sys
import os
import math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)

def numUniqueColors(line):
    totalColors = 0
    seen = set()
    for char in line:
        if char not in seen and char != '?':
            seen.add(char)
            totalColors += 1
    return totalColors

def isDefined(char):
    return char != '?' and char != '#'

def stringSet(string, index, val):
    strList = list(string)
    strList[index] = val
    return ''.join(strList)

def minInstructionsNeeded(line):
    numColors = numUniqueColors(line)
    start = max(numColors, 1)
    for instrLen in range(start, len(line) + 1):
        initialStr = line[:instrLen]
        valid = True
        for windowNum in range(1, math.ceil(len(line) / instrLen)):
            windowStart = windowNum * instrLen
            windowEnd = windowStart + instrLen
            nextWindow = ''
            if windowEnd < len(line):
                nextWindow = line[windowStart:windowEnd]
            else:
                suffixLen = windowEnd - len(line)
                nextWindow = line[windowStart:] + (suffixLen * '#')
            for i in range(instrLen):
                next = nextWindow[i]
                initial = initialStr[i]
                # 2 defined colors don't match, not valid and break
                if isDefined(next) and isDefined(initial) and next != initial:
                    valid = False
                    break
                # match, continue
                if next == initial:
                    continue
                # window reached the end of the line, break
                if next == '#':
                    break
                # if initial was a blank but next is defined, every following window needs to match
                if isDefined(next) and not isDefined(initial):
                    initialStr = stringSet(initialStr, i, next)
            if not valid:
                break
        if valid:
            print(f'{instrLen}\t{initialStr}\t: {line}')
            return instrLen


fullLine = ''
for line in input.splitlines():
    fullLine += line
    print(fullLine)

total = 0
minNeeded = minInstructionsNeeded(fullLine)
total += minNeeded
    
print()
print(total)
