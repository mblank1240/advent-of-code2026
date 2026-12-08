# aoc 2026 day 3

with open('input.txt') as f:
    grid = [list(line) for line in f.read().splitlines()]

def part1(input):
    for r in range(len(input)):
        for c in range(len(input[r])):
            if input[r][c] == '*':
                pass
