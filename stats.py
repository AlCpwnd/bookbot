def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def get_num_words(path_to_file):
    file_words = get_book_text(path_to_file).split()
    return len(file_words)

def get_num_characters(path_to_file):
    charater_count = {}
    for c in get_book_text(path_to_file).lower():
        if c in charater_count:
            charater_count[c] += 1
        else:
            charater_count[c] = 1
    return charater_count

def sort_on(items):
    return items["num"]

def dictionary_to_pairs(dictionary):
    output = []
    for item in dictionary.keys():
        output.append({"char": item, "num": dictionary[item]})
    output.sort(reverse=True, key=sort_on)
    return output
