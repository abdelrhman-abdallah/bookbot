from stats import get_num_words,get_num_characters,sort_characters_by_count;
import sys;

def get_book_text(file_path):
    with open(file_path) as file:
        return file.read()

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_file_path = sys.argv[1]
        book_text = get_book_text(f'{book_file_path}')
        num_words = get_num_words(book_text)
        print("============ BOOKBOT ============")
        print(f"Analyzing book found at {book_file_path}...")
        print("----------- Word Count ----------")
        print(f"Found {num_words} total words")
        print("--------- Character Count -------")
        num_characters = get_num_characters(book_text)
        sorted_list_of_dicts = sort_characters_by_count(num_characters)
        for item in sorted_list_of_dicts:
            if item["char"].isalpha():
                char = item["char"]
                count = item["count"]
                print(f"{char}: {count}")

main()