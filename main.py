from stats import do_count_words


def get_book_text(path):
    with open(path) as f:
        return f.read()


def main():
    content = get_book_text("books/frankenstein.txt")
    num_words = do_count_words(content)
    print(f"Found {num_words} total words")

main()

