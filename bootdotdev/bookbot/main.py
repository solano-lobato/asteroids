from stats import words_counter, character_counter, chars_dict_to_sorted_list

def get_book_text(book_path):
    with open(book_path, encoding="latin-1") as f:
        f_contents =  f.read()

    return f_contents

def print_report(book_path, word_count, sorted_list_char):
    print(f"""============ BOOKBOT ============
    Analyzing book found at {book_path}...
    ----------- Word Count ----------
    Found {word_count} total words
    --------- Character Count -------""")
    for item in sorted_list_char:
        if item[0].isalpha():
            print(f"{item[0]}: {item[1]} \n")
        else:
            continue
    print("============= END ===============")




def main():
    import sys
    print("Usage: python3 main.py <path_to_book>")
    book_path = sys.argv[1]
    given_book = get_book_text(book_path)
    word_count = words_counter(given_book)
    character_count = character_counter(given_book)
    sorted_char_list = chars_dict_to_sorted_list(character_count)
    print_report(book_path, word_count, sorted_char_list)

main()
