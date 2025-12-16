def do_count_words(text):
    return len(text.split())

def do_count_letters(text):
    letters_count = {}
    letters = {}
    for ch in text.lower():
        if ch not in letters_count:
            letters_count[ch] = 0
        letters_count[ch] += 1

    return letters_count