from pathlib import Path
import re

BOOK_PATH = Path("book.txt")
stop_words = {"a","an","the","and","or","but","is","are","to","of","in","on","for","with"}

inverted_index = {}
token_re = re.compile(r"[a-z]+")
all_lines=[]


with open(BOOK_PATH, "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):  # each line = a doc
        words = token_re.findall(line.lower())
        all_lines.append(line)
        for word in words:
            if word in stop_words:
                continue
            if word not in inverted_index:
                inverted_index[word] = set()
            inverted_index[word].add(line_number)

def return_page(term: str) -> set[int]:
    term = term.lower()
    m = token_re.fullmatch(term)
    if not m or term in stop_words:
        return set()
    return inverted_index.get(term, set())


def print_result(line_numbers: set[int]) -> None:
    if not line_numbers:
        print("Not found")
        return
    for i in sorted(line_numbers):
        # all_lines is 0-based; doc IDs are 1-based
        print(f"{i}: {all_lines[i-1].rstrip()}")

all_lines_numbers=set(range(1,len(all_lines)+1))

def not_(line_numbers:set[int])->set[int]:
    return all_lines_numbers - line_numbers


# print_result(return_page("human") & return_page("history"))
# print_result(return_page("human") | return_page("chimpanzees"))
print_result(not_(return_page("neanderthals")))



