from pathlib import Path

BOOK_PATH = Path("book.txt")  # Path to your book.txt file
stop_words=["a", "an", "the", "and", "or", "but", "is", "are", "to", "of", "in", "on", "for", "with"]

def convert_to_lower_case(text: str) -> str:
    return text.lower()

def is_alphabetic_(text: str) -> bool:
    return text.isalpha()


inverted_index = {}
with open(BOOK_PATH, "r") as file:
    for line_number, line in enumerate(file):
        words=line.split()
        for word_number, word in enumerate(words):
            word=convert_to_lower_case(word)
            if not is_alphabetic_(word) or word in stop_words:
                continue
            if word not in inverted_index:
                inverted_index[word]=[]
            inverted_index[word].append((line_number, word_number))

print(inverted_index)
