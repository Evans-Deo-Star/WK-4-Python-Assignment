def modify_content(text):
    # Modify the text before writing to a new file.
    # For example, convert it to uppercase.
    return text.upper()


def read_and_write_file(input_filename, output_filename):
    # Reads content from input_filename, modifies it, and writes to output_filename.
    try:
        with open(input_filename, 'r') as infile:
            content = infile.read()

        modified_content = modify_content(content)

        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)

        print(f"File successfully written to '{output_filename}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except IOError:
        print(f"Error: Could not read or write file.")


def main():
    # Ask user for input filename
    input_filename = input("Enter the name of the file to read: ").strip()
    output_filename = "modified_" + input_filename  # create a new file name

    # Process the file
    read_and_write_file(input_filename, output_filename)


if __name__ == "__main__":
    main()

 