from input_extractor import get_input_list

def main():
    inputs = get_input_list("test.txt")
    total_dials = 100
    count = 0
    dial = 50
    for input in inputs:
        rotation = input[0]
        distance = int(input[1:])
        print(rotation, distance)
        if rotation == "R":
            if distance + dial == 100:
                dial = 0
                count += 1
        if rotation == "L":
            if dial - distance == 0:
                count += 1
            if dial - distance < 0:
                dial = total_dials + abs(dial - distance)

    print(count)




if __name__ == "__main__":
    main()
