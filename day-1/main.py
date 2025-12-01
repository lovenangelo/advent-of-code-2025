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
    inputs = get_input_list("test.txt")
    count = 0
    dial = 50
    constant_max_dial = 100
    for input in inputs:
        current = int(input[1:])
        hundreds_count = current // constant_max_dial
        count += hundreds_count
        remainder = current - hundreds_count * constant_max_dial

        if input[0] == "L":
            if current - remainder <= 0:
                current = constant_max_dial - abs(remainder - dial)
            else:
                current -= remainder
        if input[0] == "R":
            if current + remainder >= 100:
                current = abs(constant_max_dial - abs(remainder + dial))
            else:
                current += remainder

        print(current, remainder, count)
        if input[0] == "L":
            if dial - current <= 0:
                dial = constant_max_dial - abs(current - dial)
            else:
                dial -= current
        if input[0] == "R":
            if current + dial >= 100:
                dial = abs(constant_max_dial - abs(current + dial))
            else:
                dial += current
        if dial == 0 or dial == 100:
            dial = 0
            count += 1
        #print(dial)

    #print(count)
if __name__ == "__main__":
    main()
