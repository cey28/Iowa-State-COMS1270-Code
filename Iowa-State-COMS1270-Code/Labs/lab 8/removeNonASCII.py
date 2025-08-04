# removeNonASCII.py
# Author: Ceylin Telli
# Date: July 24, 2025
# COM S 127 - Section 1 - Lab #8
# Description: This script removes all non-ASCII characters from a text file.

def read_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return f.read()

def removeNonASCII(content):
    clean = ""
    for ch in content:
        if 0 <= ord(ch) <= 127:
            clean += ch
    return clean

def write_clean_file(original_filename, cleaned_content):
    new_filename = original_filename.replace(".txt", "_clean.txt")
    with open(new_filename, "w", encoding="utf-8") as f:
        f.write(cleaned_content)
    print(f"Cleaned file saved as: {new_filename}")

def main():
    filename = input("Enter the name of the text file: ")
    content = read_file(filename)
    cleaned_content = removeNonASCII(content)
    write_clean_file(filename, cleaned_content)

if __name__ == "__main__":
    main()
