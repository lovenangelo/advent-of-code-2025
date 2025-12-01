from input_extractor import get_input_list
# Problem: Time

# Challenge: figure out the password?

# Notes:
#       1. Rotations
#       2. Rotations starts with an L or R
#       3. Left: towards lower numbers
#       4. Right: towards higher numbers
#       5. Distance: How many clicks dial rotation towards the direction
#       6. The Dial is a circle
#       7. The Dial numberes are 0 through 99

# Example:
# Dial pointing at 11. R8 would cause the dial to point at 19.
# A rotation of L19 would cause it to point at 0.

# The dial starts by pointing at 50
# The actual password is the number of times the dial is left pointing at 0 after any rotation in the sequence.

# Count the number of times the dial is pointing at 0

def main():
    inputs = get_input_list("input.txt")

    count = 0
    dial = 50
    constant_max_dial = 100

    for input in inputs:
        rotation = input[0]
        distance = int(input[1:])
        hundreds_count = distance // constant_max_dial
        # count += hundreds_count
        remainder = distance - hundreds_count * constant_max_dial
        if remainder != 0:
            distance = remainder
        if rotation == "L":
            new_count, new_dial_position = handle_left_rotation(distance, dial)
            count += new_count
            dial = new_dial_position
        if rotation == "R":
            new_count, new_dial_position = handle_right_rotation(distance, dial)
            count += new_count
            dial = new_dial_position
        print("rotation:", input, "dial:", dial)
    print(count)

def handle_left_rotation(distance, dial):
    count = 0
    if dial - distance <= 0:
        dial = 100 - abs(dial - distance)
    else:
        dial = abs(dial - distance)
    if dial == 0 or dial == 100:
        dial = 0
        count += 1
    return count, dial

def handle_right_rotation(distance, dial):
    count = 0
    if dial + distance >= 100:
        dial = abs(dial + distance) - 100
    else:
        dial = abs(dial + distance)
    if dial == 100 or dial == 0:
        dial = 0
        count += 1
    return count, dial


if __name__ == "__main__":
    main()
