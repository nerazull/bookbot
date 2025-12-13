def count_words(book_text):
    num_words = book_text.split()
    return len(num_words)

def count_characters(book_text):
    characters = {}
    for character in book_text:
        lower_character = character.lower()
        if lower_character not in characters:
            characters[lower_character] = 1
        else:
            characters[lower_character] += 1
    return characters

def reporting(count_characters):
    unsorted_list = []

    for key in count_characters:
        new_dict = {}
        new_dict["char"] = key
        new_dict["num"] = count_characters[key]
        unsorted_list.append(new_dict)

    unsorted_list.sort(reverse=True, key=sort_on)
    return unsorted_list

def sort_on(item):
    return item["num"]
            