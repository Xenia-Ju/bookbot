from stats import do_count_words, do_count_letters


def get_book_text(path):
    with open(path) as f:
        return f.read()


def main():
    content = get_book_text("books/frankenstein.txt")
    num_words = do_count_words(content)
    print(f"Found {num_words} total words")
    num_letters =  do_count_letters(content)
    print(num_letters)


main()

