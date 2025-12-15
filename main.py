from stats import count_words, count_characters, reporting
import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

filepath = sys.argv[1]

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents
    
def main():
    text = get_book_text(filepath)
    words = count_words(text)
    chars = count_characters(text)
    report = reporting(chars)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")
    print(f"Found {words} total words")
    print("--------- Character Count -------")

    for item in report:
        char = item["char"]
        num = item["num"]
        if not char.isalpha():
            continue
        print (f"{char}: {num}")

    print("============= END ===============")

main()