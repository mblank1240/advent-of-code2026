# advent of code day 2 - part 1

import time

def parseinput(input):
    with open(input) as f:
        return f.read().strip()

def part1(input):

    pattern = ['r', 'o', 'y', 'g', 'b', 'v']
    count = 0
    cleanline = input
    for letter in cleanline:
        if letter == pattern[0]:
            count += 6
        while letter != pattern[0]:
            count += 1
            pattern.append(pattern[0])
            pattern.pop(0)
            # print(letter)
            # print(pattern)
            # time.sleep(.1)
    return(count)

# print(part1('input.txt'))


def part2(input):
    rstring = ''
    ostring = ''
    ystring = ''
    gstring = ''
    bstring = ''
    vstring = ''
    
    cleanline = parseinput(input)
    for letter in cleanline:
        if letter == 'r':
            rstring += letter
        elif letter == 'o':
            ostring += letter
        elif letter == 'y':
            ystring += letter
        elif letter == 'g':
            gstring += letter
        elif letter == 'b':
            bstring += letter
        elif letter == 'v':
            vstring += letter
    instruction = rstring + vstring + bstring + gstring + ystring + ostring
    return part1(instruction)

print(part2('input.txt'))
