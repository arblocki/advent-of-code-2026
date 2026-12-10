# Advent of code Year 2026 Day 7 solution
# Author = Drew Blocki
# Date = December 2026

from collections import defaultdict
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)
lines = input.splitlines()

formulas = defaultdict(list)
found = set()
locations = defaultdict(tuple)

SEARCH = 'X'

def getExactCoordinates(description):
    return [int(coordStr) for coordStr in description[3:].split(',')]

def getShiftedCoordinates(description):
    deltaCoord, base = description.split(' from ')
    xDelta, yDelta = [int(coordStr) for coordStr in deltaCoord.split(',')]
    baseCoord = locations[base] if base in locations else None
    if not baseCoord:
        return None
    return (baseCoord[0] + xDelta, baseCoord[1] + yDelta)

def getMidpointCoordinates(description):
    a, b = description[8:].split(' and ')
    aCoord = locations[a] if a in locations else None
    bCoord = locations[b] if b in locations else None
    if not aCoord or not bCoord:
        return None
    itemCoordX = int((aCoord[0] + bCoord[0]) // 2)
    itemCoordY = int((aCoord[1] + bCoord[1]) // 2)
    return (itemCoordX, itemCoordY)

def printFormulas():
    for item, formulaList in formulas.items():    
        print(f'\'{item}\': {formulaList}')
        
def printLocations():
    for item, location in locations.items():
        print(f'\'{item}\': {location}')
        
def tracePaths(item, depth, seen):
    depthPrefix = '\t' * depth
    print(f'{depthPrefix}Searching for {item}')
    if item in locations:
        print(f'{depthPrefix}FOUND {item} AT {locations[item]}')
        return
    if item in seen:
        print(f'Already reached {item}, stopping to not create infinite loop')
        return
    else:
        seen.add(item)
    for formulaItem, formulaList in formulas.items():
        outString = f'\'{formulaItem}\': {formulaList}'
        nextItems = []
        if item == formulaItem:
            for formula in formulaList:
                if formula['type'] == 'shift':
                    print(f'{depthPrefix}{outString}')
                    nextItems.append(formula['base'])
                elif formula['type'] == 'between': 
                    print(f'{depthPrefix}{outString}')
                    nextItems.extend(formula['ends'])
        else:
            for formula in formulaList:
                if formula['type'] == 'shift' and formula['base'] == item:
                    print(f'{depthPrefix}{outString}')
                    nextItems.append(formulaItem)
                elif formula['type'] == 'between' and item in formula['ends']:
                    print(f'{depthPrefix}{outString}')
                    nextItems.append(formulaItem)
                    nextItems.extend(formula['ends'])
        for nextItem in nextItems:
            if nextItem not in seen:
                tracePaths(nextItem, depth + 1, seen.copy())

# def canFindItem(item, depth=0):
#     depthPrefix = '\t' * depth
#     print(f'{depthPrefix}finding {item}')
#     if item in locations:
#         print(f'{depthPrefix}FOUND')
#         return True
#     else:
#         formulaList = formulas[item]
#         for formula in 

for line in lines:
    item, description = line.split(' is ')
    if 'at' in description:
        formulas[item].append({ 'type': 'exact', 'coord': getExactCoordinates(description) })
    elif 'from' in description:
        deltaCoord, base = description.split(' from ')
        xDelta, yDelta = [int(coordStr) for coordStr in deltaCoord.split(',')]
        formulas[item].append({ 'type': 'shift', 'coord': (xDelta, yDelta), 'base': base })
    else:
        formulas[item].append({ 'type': 'between', 'ends': description[8:].split(' and ') })

# next = [SEARCH]
# while len(next) == 0:
#     nextItem = next.pop(0)
#     nextFormulas = formulas[nextItem]

# absolute locations
for line in lines:
    item, description = line.split(' is ')
    if item == SEARCH or 'at' not in description:
        continue
    x, y = getExactCoordinates(description)
    found.add(item)
    locations[item] = (x, y)

iteration = 1
lastFound = 0
while len(found) != lastFound:
    lastFound = len(found)
    # translations
    for line in lines:
        item, description = line.split(' is ')
        if item in locations or item == SEARCH or 'from' not in description:
            continue
        itemLoc = getShiftedCoordinates(description)
        if itemLoc:
            found.add(item)
            locations[item] = itemLoc

    # Between's (of letters)
    for line in lines:
        item, description = line.split(' is ')
        if item == SEARCH or 'between' not in description:
            continue
        itemLoc = getMidpointCoordinates(description)
        if itemLoc:
            found.add(item)
            locations[item] = itemLoc
    iteration += 1

printFormulas()
print()
print('---')
print()
printLocations()

print()
print('---')
print()

tracePaths(SEARCH, 0, set())

# shovel
shovel = None
for line in lines:
    item, description = line.split(' is ')
    if item == SEARCH:
        if 'at' in description:
            shovel = getExactCoordinates(description)
        elif 'from' in description:
            shovel = getShiftedCoordinates(description)
        else:
            shovel = getMidpointCoordinates(description)

print(f'SHOVEL: {shovel[0]},{shovel[1]}')