import sys
from stats import do_count_words, do_count_letters, sort_by_count


def get_book_text(path):
    with open(path) as f:
        return f.read()


def main(book_link):
    content = get_book_text(book_link)
    num_words = do_count_words(content)
    num_letters = do_count_letters(content)

    print("============ BOOKBOT ============")
    print("Analyzing book found at " + book_link)
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    
    sorted_letters = sort_by_count(num_letters)

    for line in sorted_letters:
        if not line["key"].isalpha():
            continue
        print(line["key"] + ": " + str(line["value"]))

    print("--------- Character Count -------")



# book_link = "books/frankenstein.txt"

if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    book_link = sys.argv[1]

    main(book_link)

