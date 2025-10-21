def read_and_write_file(input_path, output_path):
    try:
        with open(input_path, 'r') as infile:
            data = infile.read()

        # Modify the content — example: reverse lines
        modified = '\n'.join(line[::-1] for line in data.splitlines())

        with open(output_path, 'w') as outfile:
            outfile.write(modified)

        print(f"Modified content written to '{output_path}'.")

    except FileNotFoundError:
        print(f"Error: File '{input_path}' not found.")
    except IOError as e:
        print(f"I/O error occurred: {e}")


def handle_user_file_input():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r') as file:
            print("\n--- File Content ---")
            print(file.read())

    except FileNotFoundError:
        print(f"Error: File '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied for '{filename}'.")
    except Exception as e:
        print(f"Unexpected error: {e}")


if __name__ == "__main__":
    # Run error handling lab
    handle_user_file_input()

    # Run file read & write challenge
    read_and_write_file("input.txt", "output.txt")
