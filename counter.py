import os
import re
from collections import Counter

def load_text_files():
    """Reads all .txt files in the current folder and combines their content."""
    combined_text = ""
    for filename in os.listdir():
        if filename.endswith(".txt"):
            with open(filename, "r", encoding="utf-8") as file:
                combined_text += file.read().lower() + " "
    return combined_text

def preprocess_text(text):
    """Cleans the text: removes punctuation and non-alphabetic characters, returns word list."""
    words = re.findall(r'\b[a-z]+\b', text)
    return words

def main():
    all_text = load_text_files()
    words = preprocess_text(all_text)
    
    word_counts = Counter(words)
    
    print("Top 50 Most Common Words Across All Files:\n")
    for word, count in word_counts.most_common(50):
        print(f"{word}: {count}")

if __name__ == "__main__":
    main()
