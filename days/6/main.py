# Advent of code Year 2026 Day 6 solution
# Author = Drew Blocki
# Date = December 2026

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input
from collections import defaultdict
import math

input = get_input(__file__)

# build full map of all connections of a light
# determine which ones are corners and edges, mark degree as 0
# iterate over 0's, mark everything that hasn't been marked yet as a 0
# continue with 1's and so on
# there should be 1 light with max degree

# map: id -> list of connected ids
connections = defaultdict(set)
# map: degree -> list of light ids
lightsByDegree = defaultdict(list)
# map: id -> degree
degreeMap = defaultdict(int)
# every id that has already been marked
marked = set()
# keep set of corner ids
corners = set()

COORD_1 = (11, 20)
COORD_2 = (10, 22)
COORD_3 = (12, 20)
minX = 10
minY = 20

# The light with ID 1 goes at coordinates 47,30 (18)
# normalize coords would be (4,27) or (27,4)
# The light with ID 2 goes at coordinates 29,59 (19)
# The light with ID 3 goes at coordinates 56,35 (32)
size = 41
minX = 29
minY = 30
# if square started at 0,0 -- 2026 would be at 13,25 (or 25,13)
# 
# Square starts at (20,26)?

# Perform BFS to get distance to each light
def bfsFromId(id):
    visited = set()
    visited.add(id)
    distanceMap = defaultdict(int)
    distanceMap[id] = 0
    queue = [(id, 0)]
    while len(queue):
        next = queue.pop(0)
        nextId, dist = next
        distanceMap[nextId] = dist
        connectionsList = connections[nextId]
        for connId in connectionsList:
            if connId not in visited:
                visited.add(connId)
                queue.append((connId, dist + 1))
    return distanceMap
                
# link all connections
for line in input.splitlines():
    id, connectionsList = line.split('-')
    for connectionId in connectionsList.split(','):
        connections[id].add(connectionId)
        connections[connectionId].add(id)
        
# mark edges and corners
for id, connectionsList in connections.items():
    numConnections = len(connectionsList)
    if numConnections == 2 or numConnections == 3:
        if numConnections == 2:
            corners.add(id)
        lightsByDegree[0].append(id)
        degreeMap[id] = 0
        marked.add(id)

# iterate until we've marked every light with a degree
currentDegree = 0
while len(marked) < len(connections):
    degreeIdList = lightsByDegree[currentDegree]
    for id in degreeIdList:
        for connectionId in connections[id]:
            if connectionId not in marked:
                lightsByDegree[currentDegree + 1].append(connectionId)
                degreeMap[connectionId] = currentDegree + 1
                marked.add(connectionId)
    currentDegree += 1


def part2():
    
    # iterate over corner BFS to see which one matches distances
    topLeftCornerId = None
    correctDistanceMap = None
    for cornerId in corners:
        distanceMap = bfsFromId(cornerId)
        # small example heuristics
        if distanceMap['1'] < distanceMap['2'] \
            and distanceMap['2'] < distanceMap['3']:
            topLeftCornerId = cornerId
            correctDistanceMap = distanceMap
            
    distMap1 = bfsFromId('1')
    distMap2 = bfsFromId('2')
    distMap3 = bfsFromId('3')
    
    print(f'TopLeftCorner: {topLeftCornerId}')
    print()
    print(f'1: distFromCorner = {correctDistanceMap['1']}, degree = {degreeMap['1']}, distFrom2026 = {distMap1['2026']}')
    print(f'2: distFromCorner = {correctDistanceMap['2']}, degree = {degreeMap['2']}, distFrom2026 = {distMap2['2026']}')
    print(f'3: distFromCorner = {correctDistanceMap['3']}, degree = {degreeMap['3']}, distFrom2026 = {distMap3['2026']}')
    print(f'2026: dist = {correctDistanceMap['2026']}, degree = {degreeMap['2026']}')


def part1():
    print(f'total size: {int(math.sqrt(len(marked)))}')
    highestDegreeIds = lightsByDegree[currentDegree]
    assert(len(highestDegreeIds) == 1)
    print(highestDegreeIds[0])


# part1()        
part2()   
