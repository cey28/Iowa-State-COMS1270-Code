# bookAnalysis.py
# Author: Ceylin Telli
# Date: July 24, 2025
# COM S 127 - Section 1 - Lab #8
# Description: Analyzes word frequencies in a text file and outputs a sorted word count file.

def analyzeBook(filename):
    """Reads the file and returns a dictionary with word counts."""
    count = {}
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            for word in line.split():
                
                word = word.replace('_', '').replace('"', '').replace(',', '').replace('.', '')
                word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
                word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
                word = word.replace(']', '').replace(';', '')
                
                word = word.lower()
                
                if word.isalpha():
                    count[word] = count.get(word, 0) + 1
    return count

def outputAnalysis(count_dict, filename):
    """Outputs the sorted word counts to <filename>_analysis.txt."""
    keys = list(count_dict.keys())
    keys.sort()
    out_filename = filename.replace(".txt", "_analysis.txt")
    with open(out_filename, "w", encoding="utf-8") as out:
        for word in keys:
            out.write(f"{word} {count_dict[word]}\n")
    print(f"Analysis saved as: {out_filename}")

def main():
    filename = input("Enter the name of the text file: ")
    counts = analyzeBook(filename)
    outputAnalysis(counts, filename)

if __name__ == "__main__":
    main()
