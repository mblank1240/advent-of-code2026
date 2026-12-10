#aoc 2026 day 5
# [1->9] [*5] [/3] [2] [0->8] [*7] [bksp] [oct] [9]

import time

with open('input.txt') as f:
    buttons = f.read().split()

# print(buttons)

def generate_combos(buttons):
    combos = []
    for button_one in buttons:
        for button_two in buttons:
            for button_three in buttons:
                combo = [button_one, button_two, button_three]
                combos.append(combo)
    return combos

def apnd(calc, x):
    calc = str(calc) + str(x)
    return(int(calc))

def swap(calc, x, y):
    string = list(str(calc))
    for c in range(len(string)):
        if string[c] == str(x):
            string[c] = str(y)
    calc = int("".join(string))
    return calc

def mult(calc, multiplier):
    calc = calc * multiplier
    return calc

def divd(calc, divisor):
    calc = calc//divisor
    return calc

def bksp(calc):
    calc = str(calc)[:-1]
    return int(calc)

def octal(calc):
    calc = oct(calc)
    return int(calc[2:])

def calculate(combos):
    calc = 0
    for combo in combos:
        print(combo)
        # time.sleep(2)
        for inst in combo:
            print(inst)
            # time.sleep(2)
            if '>' in inst:
                calc = swap(calc, inst[1], inst[3])
                # print('swap')
            elif '*' in inst:
                calc = mult(calc, inst[1])
            elif '/' in inst:
                cacl = divd(calc, inst[1])
            elif inst == '[bksp]':
                calc = bksp(calc)
            elif inst == '[oct]':
                cacl = octal(calc)
            else:
                calc = apnd(calc, inst[1])
            print(calc)
    print(calc)
    return calc


def part1(buttons):
    combos = generate_combos(buttons)
    total = calculate(combos)
    return total

print(part1(buttons))
