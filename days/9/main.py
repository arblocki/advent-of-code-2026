# Advent of code Year 2026 Day 9 solution
# Author = Drew Blocki
# Date = December 2026

import copy
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

sys.setrecursionlimit(100000) 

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

OPPOSITE = {'U': 'D', 'D': 'U', 'L': 'R', 'R': 'L'}
DELTA = {'U': (-1, 0), 'R': (0, 1), 'D': (1, 0), 'L': (0, -1)}

# which shapes could go at (row, col) given what's around it
def findCandidateTiles(currMap, row, col):
    candidates = []
    for shape in SEARCH_MAP:
        good = True
        for d in 'URDL':
            r = row + DELTA[d][0]
            c = col + DELTA[d][1]
            wants = d in SEARCH_MAP[shape]
            if r < 0 or c < 0 or r >= numRows or c >= numCols or currMap[r][c] == '#':
                if wants:
                    good = False
                    break
                continue
            other = currMap[r][c]
            if other == '.':
                continue
            # neighbor is already a trace, does it point at us?
            if (OPPOSITE[d] in SEARCH_MAP[other]) != wants:
                good = False
                break
        if good:
            candidates.append(shape)
    return candidates

# walk the chain from this tile, if it comes back around to us its a loop
def containsLoop(currMap, row, col):
    start = (row, col)
    prev = None
    curr = start
    length = 0
    while True:
        length += 1
        nextCell = None
        for d in SEARCH_MAP[currMap[curr[0]][curr[1]]]:
            r = curr[0] + DELTA[d][0]
            c = curr[1] + DELTA[d][1]
            if (r, c) == prev:
                continue
            nextCell = (r, c)
            break
        if currMap[nextCell[0]][nextCell[1]] == '.':
            return None
        if nextCell == start:
            return length
        prev = curr
        curr = nextCell
        # NOTE: if both neighbors are the same tile this breaks, shouldnt happen tho

# set whatever tiles we're forced to set, returns False if we hit a dead end
def propagate(currMap, queue):
    while len(queue):
        row, col = queue.pop()
        if currMap[row][col] != '.':
            continue
        candidates = findCandidateTiles(currMap, row, col)
        if len(candidates) == 0:
            return False
        if len(candidates) > 1:
            continue
        currMap[row][col] = candidates[0]
        lenLoop = containsLoop(currMap, row, col)
        if lenLoop and lenLoop < numTiles:
            return False
        for d in 'URDL':
            r = row + DELTA[d][0]
            c = col + DELTA[d][1]
            if 0 <= r < numRows and 0 <= c < numCols and currMap[r][c] == '.':
                queue.append((r, c))
    return True

def pickTile(currMap):
    # prefer a tile that's right next to a trace pointing at it, those have fewer options
    fallback = None
    for row in range(numRows):
        for col in range(numCols):
            if currMap[row][col] != '.':
                continue
            if fallback is None:
                fallback = (row, col)
            for d in 'URDL':
                r = row + DELTA[d][0]
                c = col + DELTA[d][1]
                if 0 <= r < numRows and 0 <= c < numCols and currMap[r][c] in OPEN_CONNECTIONS[OPPOSITE[d]] and False:
                    pass
                if 0 <= r < numRows and 0 <= c < numCols and currMap[r][c] in SEARCH_MAP and OPPOSITE[d] in SEARCH_MAP[currMap[r][c]]:
                    return (row, col)
    return fallback

def guessTiles(currMap, depth=0):
    coords = pickTile(currMap)
    if coords is None:
        return currMap
    row, col = coords
    # print(f'({depth}) guessing ({row}, {col})')
    for candidate in findCandidateTiles(currMap, row, col):
        newMap = [line[:] for line in currMap]
        newMap[row][col] = candidate
        lenLoop = containsLoop(newMap, row, col)
        if lenLoop and lenLoop < numTiles:
            continue
        queue = []
        for d in 'URDL':
            r = row + DELTA[d][0]
            c = col + DELTA[d][1]
            if 0 <= r < numRows and 0 <= c < numCols and newMap[r][c] == '.':
                queue.append((r, c))
        if not propagate(newMap, queue):
            continue
        res = guessTiles(newMap, depth+1)
        if res:
            return res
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
    # do the forced stuff everywhere first
    allTiles = [(r, c) for r in range(numRows) for c in range(numCols) if map[r][c] == '.']
    propagate(map, allTiles)
    loopMap = guessTiles(map)
    if loopMap:
        print()
        print(f'loop found:')
        for line in loopMap:
            print(''.join(line))
        print(scoreTiles(loopMap))

# part1()
part2()

