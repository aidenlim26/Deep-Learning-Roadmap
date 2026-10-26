#Create a program that counts the number of words, characters, and lines in a given text file.
#This will give you experience with file I/O operations and string manipulation.

# TODO: Make a small text file (e.g. sample.txt) in this folder to test with.
#   - Put a few lines in it, including a blank line, so you can check your counts.


def read_file(filename):
    # 1. Open the file in read mode using a "with" block (it closes the file for you).
    # 2. Read the whole contents into one string.
    # 3. Return that string.
    # 4. If the file doesn't exist, Python raises FileNotFoundError.
    #    Catch it with try/except, print a friendly message, and return None.
    pass


def count_lines(text):
    # 1. Split the text into lines (there's a string method for this).
    # 2. Return how many lines there are.
    # Think about: should blank lines count? Decide and be consistent.
    pass


def count_words(text):
    # 1. Split the text into words. split() with no arguments splits on any
    #    whitespace (spaces, tabs, newlines) and ignores extra spaces.
    # 2. Return how many words there are.
    pass


def count_characters(text, include_spaces=True):
    # 1. If include_spaces is True, return the length of the whole text.
    # 2. If False, remove spaces (and newlines) first, then return the length.
    # Think about: do newline characters count as characters? Decide.
    pass


def display_results(filename, lines, words, chars, chars_no_spaces):
    # 1. Print the filename as a heading.
    # 2. Print each count on its own line with a clear label,
    #    e.g. "Lines: ...", "Words: ...".
    pass


def main():
    # 1. Ask the user for the filename and strip spaces.
    # 2. Call read_file. If it returned None, stop (the file wasn't found).
    # 3. Call each count function and store the results.
    # 4. Pass everything to display_results.
    # 5. (Optional) Loop so the user can check another file, with a way to quit.
    pass


# Stretch goals (once everything above works):
#   - Find the most common words (a dictionary of word -> count, or collections.Counter).
#     Lowercase words and strip punctuation first, so "The" and "the," count as the same word.
#   - Find the longest word and the average word length.
#   - Count sentences (look for . ! ?).
#   - Write the results to a new file instead of only printing them.


main()
