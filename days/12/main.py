# Advent of code Year 2026 Day 12 solution
# Author = Drew Blocki
# Date = December 2026

import heapq
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from utils import get_input

input = get_input(__file__)

START = 'T'

def parseInput(text):
    blocks = [block.splitlines() for block in re.split(r'\n\s*\n', text.strip())]
    recursiveMaps, mundaneMaps = {}, {}
    for i in range(0, len(blocks), 3):
        header, recursive, mundane = blocks[i:i+3]
        name = header[0].split('"')[1]  # 'Room "T":' -> 'T'
        recursiveMaps[name] = recursive
        mundaneMaps[name] = mundane
    return recursiveMaps, mundaneMaps

LEVELS = 8
L, U, R, D = range(4)
STEP = {L: (0, -1), U: (-1, 0), R: (0, 1), D: (1, 0)}
OPPOSITE = {L: R, U: D, R: L, D: U}


def shortestPath(starts, isGoal, neighbors):
    best = {start: 0 for start in starts}
    queue = [(0, start) for start in starts]
    heapq.heapify(queue)
    while queue:
        dist, node = heapq.heappop(queue)
        if dist > best[node]:
            continue
        if isGoal(node):
            return dist
        for nxt, cost in neighbors(node):
            if nxt not in best or dist + cost < best[nxt]:
                best[nxt] = dist + cost
                heapq.heappush(queue, (dist + cost, nxt))
    return None  # unreachable


def solveMundane(grid):
    size = len(grid)
    mid = size // 2
    doors = {L: (mid, 0), U: (0, mid), R: (mid, size - 1), D: (size - 1, mid)}

    def neighbors(cell):
        row, col = cell
        for dr, dc in STEP.values():
            r, c = row + dr, col + dc
            if 0 <= r < size and 0 <= c < size and grid[r][c] == '.':
                yield (r, c), 1

    return [[shortestPath([doors[a]], lambda cell: cell == doors[b], neighbors)
             for b in range(4)] for a in range(4)]


def roomNeighbors(grid, distances):
    size = len(grid)

    def neighbors(node):
        row, col, side = node
        # walk across this room to one of its other doors
        for other, cost in enumerate(distances[grid[row][col]][side]):
            if other != side and cost is not None:
                yield (row, col, other), cost
        # or take one step into the adjacent room
        r, c = row + STEP[side][0], col + STEP[side][1]
        if 0 <= r < size and 0 <= c < size:
            yield (r, c, OPPOSITE[side]), 1

    return neighbors


def expandLevel(distances):
    result = {}
    for name, grid in recursiveMaps.items():
        size = len(grid)
        mid = size // 2
        doors = [(mid, 0, L), (0, mid, U), (mid, size - 1, R), (size - 1, mid, D)]
        neighbors = roomNeighbors(grid, distances)
        result[name] = [[shortestPath([a], lambda node: node == b, neighbors)
                         for b in doors] for a in doors]
    return result


def part1():
    distances = {name: solveMundane(grid) for name, grid in mundaneMaps.items()}
    for _ in range(LEVELS):
        distances = expandLevel(distances)

    # front door: any room in the left column of T. receiving: any room in the right column.
    grid = recursiveMaps['T']
    size = len(grid)
    starts = [(row, 0, L) for row in range(size)]
    isGoal = lambda node: node[1] == size - 1 and node[2] == R
    print(shortestPath(starts, isGoal, roomNeighbors(grid, distances)))


recursiveMaps, mundaneMaps = parseInput(input)
part1()
