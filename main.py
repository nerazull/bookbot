from stats import count_words, count_characters, reporting

def get_book_text(filepath):
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents
    
def main():
    text = get_book_text("books/frankenstein.txt")
    words = count_words(text)
    chars = count_characters(text)
    report = reporting(chars)

    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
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