# Advent of code Year 2026 Day 8 solution
# Author = Drew Blocki
# Date = December 2026

import math
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)

originalSeed = ''
pwStart = 100000000000000
pwLen = 0
for line in input.splitlines():
    key, val = line.split(': ')
    if key == 'Seed':
        originalSeed = val
    elif key == 'Password start':
        pwStart += int(val)
    elif key == 'Password length':
        pwLen = int(val)

requiredLen = pwStart - 1 + pwLen

def summation(n):
    return (n * (n + 1)) // 2

def getSummationN(sum):
    return math.floor(math.sqrt((sum - len(originalSeed)) * 2))

# map from stepNum to tuple of inputRange and outputRange (also both tuples)
steps = {}
def calcStep(num):
    if num in steps:
        return steps[num]
    inputMin = num - 1
    inputMax = inputMin + num - 1
    outMin = summation(num - 1) + len(originalSeed)
    outMax = outMin + num - 1
    steps[num] = ((inputMin, inputMax), (outMin, outMax))
    return steps[num]

# Find total input range that will solve for 
def findSteps(min, maxRange):
    output = []
    step = 1
    if min > len(originalSeed):
        step = getSummationN(min)
    cursor = max(min, len(originalSeed))
    while cursor <= maxRange:
        stepData = calcStep(step)
        stepOutput = stepData[1]
        if stepOutput[0] <= cursor <= stepOutput[1]:
            output.append(stepData)
            cursor = stepOutput[1] + 1
        step += 1
    return output

memo = {}
def getSubstr(min, max):
    if (min, max) in memo:
        return memo[(min, max)]
    if max < len(originalSeed):
        return originalSeed[min:(max+1)]
    # find steps that we need
    steps = findSteps(min, max)
    # use those steps to build output string
    # recurse on each step, extract what we need to build the final output
    output = ''
    if min < len(originalSeed):
        output += originalSeed[min:]
    for stepData in steps:
        stepIn = stepData[0]
        stepOut = stepData[1]
        desiredOutputStart = None
        desiredOutputEnd = None
        # determine indices of calculated input substr that we need
        if stepOut[0] < min:
            # if we start mid-string, calculate where to start
            desiredOutputStart = min - stepOut[0]
        else:
            # otherwise, start at 0
            desiredOutputStart = 0
        
        stepOutRange = stepOut[1] - stepOut[0] + 1
        if stepOut[1] > max:
            # if we need to stop mid-string, calculate where to stop
            diff = stepOut[1] - max
            desiredOutputEnd = stepOutRange - diff
            # otherwise, we need the rest of the string so keep it None
        
        reversedSubstr = getSubstr(stepIn[0], stepIn[1])[::-1]
        if desiredOutputEnd:
            output += reversedSubstr[desiredOutputStart:desiredOutputEnd]
        else:
            output += reversedSubstr[desiredOutputStart:]
    memo[(min, max)] = output
    return output

def part1():
    seed = originalSeed
    curr = 1
    while len(seed) < requiredLen:
        start = curr - 1
        end = start + curr
        substr = seed[start:end]
        seed += substr[::-1]
        curr += 1

    start = pwStart - 1
    end = start + pwLen
    password = seed[start:end]
    print(password)

# recursive leap of faith!
def part2():
    start = pwStart - 1 # minus 1 to account for 0 indexing
    end = start + pwLen - 1 # minus 1 to account for this range being inclusive
    result = getSubstr(start, end)
    print(result)
    
part2()
    