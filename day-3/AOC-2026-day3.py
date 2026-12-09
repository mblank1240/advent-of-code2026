# aoc 2026 day 3
import time

with open('input.txt') as f:
    grid = [list(line) for line in f.read().splitlines()]

def part1(input):
    tree_count = 0
    for r in range(len(input)):
        for c in range(len(input[r])):
            if input[r][c] == '#':
                # print(str(r) + ',' + str(c))
                # print(input[r][c])
                # time.sleep(1)
                box_dimension = 1
                while r + box_dimension < len(input) and c + box_dimension < len(input):
                    if input[r+box_dimension][c] == '#' and input[r+box_dimension][c+box_dimension] == '#' and input[r][c+box_dimension] == '#':
                        tree_count += 1
                    box_dimension += 1
    return tree_count

print(part1(grid))
# print(grid)
