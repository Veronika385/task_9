def balanced_string_split(s):
    box_L = 0
    box_R = 0
    pairs = 0
    for letter in s:
        if letter == 'L':
            box_L += 1
        else:
                box_R += 1
        if box_L == box_R:
                    pairs += 1
    return pairs
