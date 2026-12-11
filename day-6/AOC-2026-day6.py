#aoc 2026 day 6

with open('input.txt') as f:
    lights = {}
    for line in f:
        bulb, cnx = line.strip().split('-',1)
        lights[bulb] = set(cnx.split(','))

for bulb in lights:
    for cnx in lights[bulb]:
        lights[cnx].add(bulb)


# print(lights)

