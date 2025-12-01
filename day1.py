INPUT_FILE = 'day1.txt'
DIAL_START = 50


def read_input():
    with open(INPUT_FILE) as file:
        return [line.strip() for line in file]


def apply_dial_rotation(dial_rotation, current_position):
    direction = dial_rotation[0]
    amount = int(dial_rotation[1:])

    result = current_position - amount if direction == 'L' else current_position + amount
    final_position = result % 100
    zero_count = 0

    if result <= 0:
        zero_count = abs(result // 100)
        if result % 100 == 0:
            zero_count += 1
        if current_position == 0:
            zero_count -= 1
    elif result >= 100:
        zero_count = result // 100
    elif final_position == 0:
        zero_count = 1

    return final_position, zero_count


def part_one():
    current_position = DIAL_START
    zeros = 0

    for dial_rotation in dial_rotations:
        current_position, _ = apply_dial_rotation(
            dial_rotation, current_position)
        if current_position == 0:
            zeros += 1
    return zeros


def part_two():
    current_position = DIAL_START
    zero_hits = 0

    for dial_rotation in dial_rotations:
        current_position, zero_count = apply_dial_rotation(
            dial_rotation, current_position)
        zero_hits += zero_count
    return zero_hits


if __name__ == '__main__':
    dial_rotations = read_input()
    result1 = part_one()
    result2 = part_two()

    print(f'Part 1: {result1}')
    print(f'Part 2: {result2}')
