import re

def extract_valid_flags(file_content):
    # Regular expression pattern to match flags with exactly 32 hex characters
    pattern = r'flag\{[0-9a-f]{32}\}'
    # Find all matches in the file content
    valid_flags = re.findall(pattern, file_content)
    return valid_flags

def main():
    # Read the file content
    with open('free_flags.txt', 'r') as file:
        content = file.read()
    
    # Extract valid flags
    valid_flags = extract_valid_flags(content)
    
    # Print each valid flag on a new line
    for flag in valid_flags:
        print(flag)

if __name__ == "__main__":
    main()
