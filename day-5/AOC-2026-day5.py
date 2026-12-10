#aoc 2026 day 5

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


def calculate(data):
    pass
