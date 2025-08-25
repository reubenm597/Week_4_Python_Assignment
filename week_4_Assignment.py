def modify_file(input_file, output_file):
    try:
        with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
            for line in infile:
                # Example modification: convert to uppercase
                modified_line = line.upper()
                outfile.write(modified_line)
        print(f"File successfully modified and saved as '{output_file}'")
    except FileNotFoundError:
        print(f"Error: Input file '{input_file}' not found.")
    except PermissionError:
        print(f"Error: Permission denied to read '{input_file}' or write to '{output_file}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

def get_filename():
    while True:
        filename = input("Enter the input filename: ")
        try:
            with open(filename, 'r') as f:
                return filename
        except FileNotFoundError:
            print("File not found. Please try again.")  
        except PermissionError:
            print("Permission denied. Please try a different file.")
        except Exception as e:
            print(f"Error reading file: {e}. Please try again.")

# Main program
def main():
    print("File Modification Program")
    print("-------------------------")
    
    # Get input filename
    input_filename = get_filename()
    
    # Get output filename
    output_filename = input("Enter the output filename: ")
    
    # Process the file
    modify_file(input_filename, output_filename)

# Run the program
if __name__ == "__main__":
    main()

    