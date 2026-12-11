#aoc 2026 day 5
# [1->9] [*5] [/3] [2] [0->8] [*7] [bksp] [oct] [9]

import time

with open('input.txt') as f:
    buttons = f.read().split()
    buttons.append('[none]')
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
    # print('calc = ', calc)
    string = list(str(calc))
    for c in range(len(string)):
        if string[c] == str(x):
            string[c] = str(y)
    calc = "".join(string)
    return int(calc)

def mult(calc, multiplier):
    # print('calc = ', calc, 'mult = ', multiplier)
    calc = int(calc) * int(multiplier)
    return calc

def divd(calc, divisor):
    calc = int(calc)//int(divisor)
    return calc

def bksp(calc):
    if len(str(calc)) == 1:
        return 0
    calc = str(calc)[:-1]
    return int(calc)

def octal(calc):
    calc = oct(calc)
    calc = int(calc[2:])
    return calc

def calculate(combos):
    total = 0
    possible_values = []
    for combo in combos:
        calc = 0
        print('starting calc = ', calc)
        print('combo = ', combo)
        
        for inst in combo:
            print('inst = ', inst)

            if '>' in inst:
                new_calc = swap(calc, inst[1], inst[4])
                if len(str(new_calc)) <= 4:
                    calc = new_calc

            elif '*' in inst:
                new_calc = mult(calc, inst[2])
                if len(str(new_calc)) <= 4:
                    calc = new_calc

            elif '/' in inst:
                new_calc = divd(calc, inst[2])
                if len(str(new_calc)) <= 4:
                    calc = new_calc

            elif inst == '[bksp]':
                new_calc = bksp(calc)
                if len(str(new_calc)) <= 4:
                    calc = new_calc

            elif inst == '[oct]':
                new_calc = octal(calc)
                if len(str(new_calc)) <= 4:
                    calc = new_calc

            elif inst == '[none]':
                pass

            else:
                # print('apnd selected')
                new_calc = apnd(calc, inst[1])
                if len(str(new_calc)) <= 4:
                    calc = new_calc
            

            print('running calc = ', calc)

        print('end calc = ', calc)

        if calc not in possible_values:
            total += calc
            possible_values.append(calc)
        print(total)
    return total


def part1(buttons):
    combos = generate_combos(buttons)
    total = calculate(combos)
    return total

# print(part1(buttons))


