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

def return_page(str:str)->int:
    return inverted_index.get(str, set())


def print_result(line_numbers:set[int])->None:
    if len(line_numbers)==0:
        print("Not found")
    for i in line_numbers:
        print(i-1,all_lines[i-1])
    print(line_numbers)

all_lines_numbers=set(range(1,len(all_lines)+1))

def not_(line_numbers:set[int])->None:


# print_result(return_page("human") and return_page("history"))
print_result(return_page("human") or return_page("chimpanzees"))



