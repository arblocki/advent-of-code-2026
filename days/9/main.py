# Advent of code Year 2026 Day 9 solution
# Author = Drew Blocki
# Date = December 2026

import copy
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)
lines = input.splitlines()

numRows = len(lines)
numCols = len(lines[0])
size = numCols * numRows
numTiles = size

map = [[['.'] for _ in range(numCols)] for _ in range(numRows)]

for row, line in enumerate(lines):
    for col, char in enumerate(line):
        map[row][col] = char
        if char == '#':
            numTiles -= 1
    
# map from a direction we're looking to what tiles allow connection    
OPEN_CONNECTIONS = {
    'U': ['|', 'F', '7'],
    'R': ['-', '7', 'J'],
    'D': ['|', 'L', 'J'],
    'L': ['-', 'F', 'L']
}

SCORE_MAP = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
}

SEARCH_MAP = {
    '|': ['U', 'D'],
    '-': ['L', 'R'],
    'F': ['D', 'R'],
    '7': ['D', 'L'],
    'L': ['U', 'R'],
    'J': ['U', 'L'],
}

def markTile(tileList, row, col):
    if tileList[0]:
        if tileList[1]:
            map[row][col] = 'L'
        if tileList[2]:
            map[row][col] = '|'
        if tileList[3]:
            map[row][col] = 'J'
    if tileList[1]:
        if tileList[2]:
            map[row][col] = 'F'
        if tileList[3]:
            map[row][col] = '-'
    if tileList[2]:
        if tileList[3]:
            map[row][col] = '7'

def inferTiles():
    done = True
    for row, line in enumerate(map):
        for col, char in enumerate(line):
            if char != '.':
                continue
            # 0 means can't connect, 1 means can
            # up right down left
            openTiles = [0, 0, 0, 0]
            knownTiles = [0, 0, 0, 0]
            if row > 0:
                if map[row-1][col] in OPEN_CONNECTIONS['U']:
                    openTiles[0] = 1
                    knownTiles[0] = 1
                if map[row-1][col] == '.':
                    openTiles[0] = 1
            if col < numCols-1:
                if map[row][col+1] in OPEN_CONNECTIONS['R']:
                    openTiles[1] = 1
                    knownTiles[1] = 1
                if map[row][col+1] == '.':
                    openTiles[1] = 1
            if row < numRows-1:
                if map[row+1][col] in OPEN_CONNECTIONS['D']:
                    openTiles[2] = 1
                    knownTiles[2] = 1
                if map[row+1][col] == '.':
                    openTiles[2] = 1
            if col > 0:
                if map[row][col-1] in OPEN_CONNECTIONS['L']:
                    openTiles[3] = 1
                    knownTiles[3] = 1
                if map[row][col-1] == '.':
                    openTiles[3] = 1
            
            if sum(knownTiles) == 2:
                done = False
                markTile(knownTiles, row, col)
            elif sum(openTiles) == 2:
                done = False
                markTile(openTiles, row, col)
    return done

def findCandidateTiles(tileList):
    candidates = []
    if tileList[0]:
        if tileList[1]:
            candidates.append('L')
        if tileList[2]:
            candidates.append('|')
        if tileList[3]:
            candidates.append('J')
    if tileList[1]:
        if tileList[2]:
            candidates.append('F')
        if tileList[3]:
            candidates.append('-')
    if tileList[2]:
        if tileList[3]:
            candidates.append('7')
    return candidates

def guessTiles(currMap, depth=0):
    coords = next(
        ((r, c) for r, row in enumerate(currMap) for c, char in enumerate(row) if char == '.'),
        None
    )
    if coords:
        row, col = coords
        # 0 means can't connect, 1 means can
        # up right down left
        openTiles = [0, 0, 0, 0]
        knownTiles = [0, 0, 0, 0]
        if row > 0 and \
            (currMap[row-1][col] in OPEN_CONNECTIONS['U'] or currMap[row-1][col] == '.'):
                openTiles[0] = 1
                if currMap[row-1][col] in OPEN_CONNECTIONS['U']:
                    knownTiles[0] = 1
        if col < numCols-1 and \
            (currMap[row][col+1] in OPEN_CONNECTIONS['R'] or currMap[row][col+1] == '.'):
                openTiles[1] = 1
                if currMap[row][col+1] in OPEN_CONNECTIONS['R']:
                    knownTiles[1] = 1
        if row < numRows-1 and \
            (currMap[row+1][col] in OPEN_CONNECTIONS['D'] or currMap[row+1][col] == '.'):
                openTiles[2] = 1
                if currMap[row+1][col] in OPEN_CONNECTIONS['D']:
                    knownTiles[2] = 1
        if col > 0 and \
            (currMap[row][col-1] in OPEN_CONNECTIONS['L'] or currMap[row+1][col] == '.'):
                openTiles[3] = 1
                if currMap[row][col-1] in OPEN_CONNECTIONS['L']:
                    knownTiles[3] = 1

        candidates = []
        if sum(knownTiles) > 2:
            return None
        if sum(knownTiles) == 2:
            candidates = findCandidateTiles(knownTiles)
        if sum(openTiles) >= 2:
            candidates = findCandidateTiles(openTiles)
        else:
            return None

        for candidate in candidates:
            newMap = copy.deepcopy(currMap)
            print(f'({depth}) \tsetting ({row}, {col}) to {candidate}')
            newMap[row][col] = candidate
            lenLoop = containsLoop(newMap, row, col)
            if lenLoop and lenLoop < numTiles:
                return None
            res = guessTiles(newMap, depth+1)
            if res:
                return res
        return None
    else:
        if isLoop(currMap):
            return currMap

def isLoop(currMap):
    print()
    print(f'checking for loop:')
    for line in currMap:
        print(''.join(line))
    queue = [(0, 0)]
    visited = set()
    while len(queue):
        next = queue.pop(0)
        row, col = next   
        if row > 0 and currMap[row-1][col] in OPEN_CONNECTIONS['U'] and \
            (row-1, col) not in visited:
            visited.add((row-1, col))
            queue.append((row-1, col))
        elif col < numCols-1 and currMap[row][col+1] in OPEN_CONNECTIONS['R'] and \
            (row, col+1) not in visited:
            visited.add((row, col+1))
            queue.append((row, col+1))
        elif row < numRows-1 and currMap[row+1][col] in OPEN_CONNECTIONS['D'] and \
            (row+1, col) not in visited:
            visited.add((row+1, col))
            queue.append((row+1, col))
        elif col > 0 and currMap[row][col-1] in OPEN_CONNECTIONS['L'] and \
            (row, col-1) not in visited:
            visited.add((row, col-1))
            queue.append((row, col-1))
    return len(visited) == numTiles

def containsLoop(currMap, rowSearch, colSearch):
    visited = set()
    containsLoop = True
    queue = [(rowSearch, colSearch)]
    while len(queue):
        next = queue.pop(0)
        row, col = next
        searchDirections = SEARCH_MAP[currMap[row][col]]
        for direction in searchDirections:
            match direction:
                case 'U':
                    up = map[row-1][col]
                    if up == '.':
                        return None
                    elif (row-1, col) not in visited:
                        visited.add((row-1, col))
                        queue.append((row-1, col))
                case 'R':
                    right = map[row][col+1]
                    if right == '.':
                        return None
                    elif (row, col+1) not in visited:
                        visited.add((row, col+1))
                        queue.append((row, col+1))
                case 'D':
                    down = map[row+1][col]
                    if down == '.':
                        return None
                    elif (row+1, col) not in visited:
                        visited.add((row+1, col))
                        queue.append((row+1, col))
                case 'L':
                    left = map[row][col-1]
                    if left == '.':
                        return None
                    elif (row, col-1) not in visited:
                        visited.add((row, col-1))
                        queue.append((row, col-1))
    if containsLoop:
        return len(visited)
    return None
    

def scoreTiles(scoreMap):
    score = 0
    for row, line in enumerate(scoreMap):
        for col, char in enumerate(line):
            if char in SCORE_MAP:
                positionFactor = 1 + row + (col * 1000)
                score += (SCORE_MAP[char] * positionFactor)
    return score

def part1():
    done = False
    while not done:
        done = inferTiles()
    for line in map:
        print(''.join(line))
    print()
    print(scoreTiles())

def part2():
    done = False
    while not done:
        done = inferTiles()
    loopMap = guessTiles(map)
    if loopMap:
        print()
        print(f'loop found:')
        for line in loopMap:
            print(''.join(line))
        print(scoreTiles(loopMap))

# part1()
part2()

