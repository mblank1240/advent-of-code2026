labels = {}
with open('input.txt', 'r') as input:
    for dcrate in input:
        crate = dcrate.strip()
        if crate in labels:
            labels[crate] += 1
        else:
            labels[crate] = 1

    first = max(labels, key=labels.get)
    labels.pop(first)
    second = max(labels, key=labels.get)
    labels.pop(second)
    third = max(labels, key=labels.get)
    labels.pop(third)
    # print(int(first)*int(second)*int(third))
    # print(labels)
    fourth = min(labels, key=labels.get)
    labels.pop(fourth)
    fifth = min(labels, key=labels.get)
    labels.pop(fifth)
    sixth = min(labels, key=labels.get)
    labels.pop(sixth)
    # print(fourth)
    # print(fifth)
    # print(sixth)
    print(int(fourth)*int(fifth)*int(sixth))
