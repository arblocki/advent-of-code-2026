# Advent of code Year 2026 Day 10 solution
# Author = Drew Blocki
# Date = December 2026

import copy
import heapq
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)
lines = input.splitlines()

currMap = []
regions = []

res = 1

for line in lines:
    if line == '':
        regions.append(copy.deepcopy(currMap))
        currMap = []
    else:
        currMap.append(line)
        
DELTA_MAP = {
    0: 'U',
    1: 'R',
    2: 'D',
    3: 'L',
}

def up(robot):
    row, col = robot
    return (row-1, col)

def right(robot):
    row, col = robot
    return (row, col+1)

def down(robot):
    row, col = robot
    return (row+1, col)

def left(robot):
    row, col = robot
    return (row, col-1)
       
def getDeltaList(robot):
    row, col = robot
    return [(row-1, col), (row, col+1), (row+1, col), (row, col-1)]

def performMove(move, robot):
    match move:
        case 'U':
            return up(robot)
        case 'R':
            return right(robot)
        case 'D':
            return down(robot)
        case 'L':
            return left(robot)
        case _:
            print(f'invalid move: {move}')
            assert(False)

# part 1 bfs
def shelterBfsCost(map, start):
    queue = [(start, 0)]
    visited = set()
    while len(queue):
        coords, dist = queue.pop(0)
        visited.add(coords)
        for searchLoc in getDeltaList(coords):
            searchRow, searchCol = searchLoc
            if searchLoc not in visited and map[searchRow][searchCol] in ['.', '@']:
                queue.append((searchLoc, dist+1))
            elif map[searchRow][searchCol] == 'S':
                return dist+1
    assert(False) # no shelter was found

def allRobotsSheltered(map, robots):
    for robot in robots:
        row, col = robot
        if map[row][col] != 'S':
            return False
    return True

def printMap(map):
    for line in map:
        print(line)

def getShelterDist(distMap, robot):
    row, col = robot
    return distMap[row][col]

def broadcastBfsCost(map, robotsStart):
    distMap = [[0] * len(map[0]) for _ in range(len(map))]
    for row in range(len(map)):
        for col in range(len(map[0])):
            tile = map[row][col]
            if tile == 'S':
                distMap[row][col] = 0
            elif tile in ['.', '@']:
                distMap[row][col] = shelterBfsCost(map, (row, col))
    
    initMaxDistRemaining = 0
    for robot in robotsStart:
        initMaxDistRemaining = max(getShelterDist(distMap, robot), initMaxDistRemaining)
    pq = [(initMaxDistRemaining, 0, tuple(robotsStart))]
    heapq.heapify(pq)
    visited = set()
    lowestCost = sys.maxsize
    while len(pq):
        minDistRemaining, cost, robots = heapq.heappop(pq)
        maxDistRemaining = 0
        if minDistRemaining >= lowestCost:
            continue
        for robot in robots:
            distRemaining = getShelterDist(distMap, robot)
            maxDistRemaining = max(distRemaining, maxDistRemaining)
        if allRobotsSheltered(map, robots) and cost < lowestCost:
            lowestCost = cost
        # determine possible moves
        moves = set()
        for robot in robots:
            for index, coords in enumerate(getDeltaList(robot)):
                searchRow, searchCol = coords
                if map[searchRow][searchCol] != '#':
                    moves.add(DELTA_MAP[index])
        for move in moves:
            newRobotsList = list(robots)
            for index, robot in enumerate(robots):
                newRow, newCol = performMove(move, robot)
                if map[newRow][newCol] != '#':
                    newRobotsList[index] = (newRow, newCol)
            newRobots = tuple(newRobotsList)
            if newRobots not in visited:
                visited.add(newRobots)
                newMaxDistRemaining = max(getShelterDist(distMap, r) for r in newRobots)
                heapq.heappush(pq, (cost+1+newMaxDistRemaining, cost+1, newRobots))
    printMap(map)
    print(f'found cost of {lowestCost}')
    return lowestCost

for regionMap in regions:
    totalRobotCost = 0
    robotPositions = [
        (row, col)
        for row, rowContents in enumerate(regionMap)
        for col, char in enumerate(rowContents)
        if char == '@'
    ]
    
    # part 1
    # for robotPos in robotPositions:
    #     totalRobotCost += shelterBfsCost(regionMap, robotPos)
        
    # part 2
    regionCost = broadcastBfsCost(regionMap, robotPositions)
    totalRobotCost += regionCost
    
    res *= totalRobotCost

print(res)
