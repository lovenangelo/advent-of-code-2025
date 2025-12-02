from input_extractor import get_input_list

def main():
    inputs = get_input_list("test.txt")
    count = 0
    dial = 50
    
    for input in inputs:
        rotation = input[0]
        distance = int(input[1:])
        
        if rotation == "L":
            new_count, new_dial_position = handle_left_rotation(distance, dial)
            count += new_count
            dial = new_dial_position
        if rotation == "R":
            new_count, new_dial_position = handle_right_rotation(distance, dial)
            count += new_count
            dial = new_dial_position
    
    print(count)

def handle_left_rotation(distance, dial):
    """
    Left rotation decreases position: dial -> dial-1 -> ... -> 1 -> 0 -> 99 -> 98 -> ...
    We cross/land on 0 when going from position 0 to position 99
    """
    count = 0
    
    if distance == 0:
        return 0, dial
    
    # Count full rotations (each 100 clicks passes through 0 once)
    count = distance // 100
    remaining = distance % 100
    
    # For remaining distance, we cross or land on 0 if remaining >= dial
    if remaining >= dial:
        count += 1
    
    # Calculate final position
    new_dial = (dial - distance) % 100
    
    return count, new_dial

def handle_right_rotation(distance, dial):
    """
    Right rotation increases position: dial -> dial+1 -> ... -> 99 -> 0 -> 1 -> ...
    We cross/land on 0 when going from position 99 to position 0
    """
    count = 0
    
    if distance == 0:
        return 0, dial
    
    # Count full rotations (each 100 clicks passes through 0 once)
    count = distance // 100
    remaining = distance % 100
    
    # For remaining distance, check if we cross/pass through 0
    # We cross 0 if dial + remaining >= 100
    if dial + remaining >= 100:
        count += 1
    
    # Calculate final position
    new_dial = (dial + distance) % 100
    
    return count, new_dial

if __name__ == "__main__":
    main()
