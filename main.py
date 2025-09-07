from stats import get_num_words, get_num_characters, sort_dictionary
from sys import argv

def main ():
    if len(argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    contents = get_book_text(argv[1])
    number_of_words = get_num_words(contents)
    characters = get_num_characters(contents)
    ordered_characters = sort_dictionary(characters)
    print(f"""============ BOOKBOT ============
            Analyzing book found at books/frankenstein.txt...
            ----------- Word Count ----------
            Found {number_of_words} total words
            --------- Character Count -------
            {ordered_characters}
            ============= END ===============""")



def get_book_text(path_to_file):
    with open(path_to_file) as f:
        # do something with f (the file) here
        file_contents = f.read()
    return file_contents

main()
