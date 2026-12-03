from stats import word_counting, character_counting, chars_dict_to_sorted_list
import sys


def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    print_report(book_path, word_counting(text), chars_dict_to_sorted_list(character_counting(text)))

def print_report(book_path, word_counting, chars_dict_to_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_counting} total words")
    print("--------- Character Count -------")
    for char in chars_dict_to_sorted_list:
        if char[0].isalpha() == True:
            print(f"{char[0]}: {char[1]}")
    print("============= END ===============")


main()




#print(f"Found {(word_counting(text))} total words")
#print(chars_dict_to_sorted_list(character_counting(text)))