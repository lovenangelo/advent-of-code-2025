def get_input_list(file_path):
    inputs = []

    try:
        with open(file_path, 'r') as file:
            for line_number, line in enumerate(file, 1):
                inputs.append(line.strip())
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    return inputs
