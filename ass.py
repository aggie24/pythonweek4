import os

def get_valid_filename():
    """Keep asking user until a valid, readable filename is provided"""
    while True:
        filename = input("\nPlease enter the filename to read: ").strip()
        
        if not filename:
            print("Error: Filename cannot be empty. Please try again.")
            continue
        
        # Check if file exists first
        if not os.path.exists(filename):
            print(f"Error: File '{filename}' does not exist. Please try again.")
            continue
        
        # Check if it's a directory
        if os.path.isdir(filename):
            print(f"Error: '{filename}' is a directory, not a file. Please enter a filename.")
            continue
        
        # Check file size (warn for large files)
        try:
            file_size = os.path.getsize(filename)
            if file_size > 10000000:  # 10MB limit
                confirm = input(f"Warning: File is {file_size/1000000:.1f}MB. Continue? (y/n): ").lower()
                if confirm != 'y':
                    continue
        except OSError:
            print(f"Error: Cannot access file '{filename}'.")
            continue
        
        # Try to open the file to check readability
        try:
            with open(filename, 'r', encoding='utf-8') as test_file:
                test_file.read(100)  # Try reading first 100 characters
            return filename
        
        except PermissionError:
            print(f"Error: Permission denied to read file '{filename}'. Please check file permissions.")
        
        except UnicodeDecodeError:
            print(f"Error: File '{filename}' appears to be a binary file or uses special encoding.")
            retry = input("Would you like to try anyway? (y/n): ").lower()
            if retry == 'y':
                return filename
        
        except Exception as e:
            print(f"Error reading file: {e}. Please try a different filename.")

def get_output_filename(input_filename):
    """Generate or get output filename from user"""
    base_name = os.path.splitext(input_filename)[0]
    default_output = f"{base_name}_modified.txt"
    
    output_file = input(f"Enter output filename (press Enter for '{default_output}'): ").strip()
    
    if not output_file:
        output_file = default_output
    
    # Check if output file already exists
    if os.path.exists(output_file):
        overwrite = input(f"File '{output_file}' already exists. Overwrite? (y/n): ").lower()
        if overwrite != 'y':
            return get_output_filename(input_filename)  # Ask again
    
    return output_file

def choose_modification():
    """Let user choose how to modify the file"""
    print("\nChoose modification type:")
    print("1. Convert to UPPERCASE")
    print("2. Convert to lowercase")
    print("3. Title Case")
    print("4. Reverse text")
    print("5. Remove empty lines")
    print("6. Add line numbers")
    print("7. Double space lines")
    
    while True:
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice in ['1', '2', '3', '4', '5', '6', '7']:
            return int(choice)
        else:
            print("Invalid choice. Please enter a number between 1-7.")

def apply_modification(content, choice):
    """Apply the chosen modification to the content"""
    if choice == 1:  # UPPERCASE
        return content.upper()
    
    elif choice == 2:  # lowercase
        return content.lower()
    
    elif choice == 3:  # Title Case
        return content.title()
    
    elif choice == 4:  # Reverse text
        return content[::-1]
    
    elif choice == 5:  # Remove empty lines
        lines = content.split('\n')
        non_empty_lines = [line for line in lines if line.strip()]
        return '\n'.join(non_empty_lines)
    
    elif choice == 6:  # Add line numbers
        lines = content.split('\n')
        numbered_lines = [f"{i+1}: {line}" for i, line in enumerate(lines)]
        return '\n'.join(numbered_lines)
    
    elif choice == 7:  # Double space lines
        lines = content.split('\n')
        return '\n\n'.join(lines)

def process_file(input_filename, output_filename, modification_choice):
    """Read input file, modify content, and write to output file"""
    try:
        # Read the input file
        print(f"Reading file: {input_filename}")
        with open(input_filename, 'r', encoding='utf-8') as infile:
            content = infile.read()
        
        print(f"Original file size: {len(content)} characters")
        
        # Apply modification
        print("Applying modification...")
        modified_content = apply_modification(content, modification_choice)
        
        # Write to output file
        print(f"Writing to: {output_filename}")
        with open(output_filename, 'w', encoding='utf-8') as outfile:
            outfile.write(modified_content)
        
        print(f"Modified file size: {len(modified_content)} characters")
        print("✓ File processing completed successfully!")
        
        # Show preview
        lines = modified_content.split('\n')
        print(f"\nPreview (first 3 lines):")
        for i, line in enumerate(lines[:3]):
            if line:  # Only show non-empty lines
                preview = line[:50] + "..." if len(line) > 50 else line
                print(f"  {preview}")
        if len(lines) > 3:
            print("  ...")
        
        return True
    
    except PermissionError:
        print(f"Error: Permission denied to write to '{output_filename}'.")
        return False
    
    except Exception as e:
        print(f"Error during file processing: {e}")
        return False

def main():
    print("=== File Modifier Program ===")
    print("This program reads a file, modifies it, and saves to a new file.\n")
    
    # Get input filename with error handling
    input_filename = get_valid_filename()
    
    # Let user choose modification type
    modification_choice = choose_modification()
    
    # Get output filename
    output_filename = get_output_filename(input_filename)
    
    # Process the file
    success = process_file(input_filename, output_filename, modification_choice)
    
    if success:
        print(f"\n🎉 Success! Modified file saved as: {output_filename}")
    else:
        print(f"\n❌ File processing failed. Please try again.")

# Alternative: Process large files line by line (memory efficient)
def process_large_file(input_filename, output_filename, modification_choice):
    """Process very large files without loading everything into memory"""
    modification_functions = {
        1: str.upper,
        2: str.lower,
        3: str.title,
        4: lambda s: s[::-1],
    }
    
    try:
        line_count = 0
        with open(input_filename, 'r', encoding='utf-8') as infile, \
             open(output_filename, 'w', encoding='utf-8') as outfile:
            
            if modification_choice == 5:  # Remove empty lines
                for line in infile:
                    if line.strip():  # Only write non-empty lines
                        outfile.write(line)
                        line_count += 1
            
            elif modification_choice == 6:  # Add line numbers
                for i, line in enumerate(infile, 1):
                    outfile.write(f"{i}: {line}")
                    line_count += 1
            
            elif modification_choice == 7:  # Double space
                for line in infile:
                    outfile.write(line)
                    if line.strip():  # Add extra newline for non-empty lines
                        outfile.write('\n')
                    line_count += 1
            
            elif modification_choice in modification_functions:
                for line in infile:
                    modified_line = modification_functions[modification_choice](line)
                    outfile.write(modified_line)
                    line_count += 1
        
        print(f"Processed {line_count} lines successfully!")
        return True
    
    except Exception as e:
        print(f"Error processing large file: {e}")
        return False

if_name_=="_main_":
main()