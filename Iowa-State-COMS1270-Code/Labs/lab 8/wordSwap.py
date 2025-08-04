# wordSwap.py
# Author: Ceylin Telli
# Date: July 24, 2025
# COM S 127 - Section 1 - Lab #8
# Description: Replaces each unique word in a sentence with a randomly chosen word from the sentence.

import random

def create_word_map(words):
    word_map = {}
    for word in words:
        word_map[word] = random.choice(words)
    return word_map

def swap_words(sentence):
    words = sentence.split()
    word_map = create_word_map(words)
    swapped = " ".join(word_map[word] for word in words)
    return word_map, swapped

def main():
    sentence = input("Enter a sentence: ")
    word_map, swapped_sentence = swap_words(sentence)
    print(word_map)
    print(swapped_sentence)

if __name__ == "__main__":
    main()
