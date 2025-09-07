def get_num_words(text):
    array_of_words = text.split()
    number_of_words = len(array_of_words)
    return number_of_words

def get_num_characters(text):
    characters = {}
    text = text.lower()
    for character in text:
        if character in characters:
            characters[character] += 1
        else:
            characters[character] = 1
    return characters
    
def sort_on(items):
    return items["num"]
    

def sort_dictionary(dicc):
    result = []
    for key, val in dicc.items():
        if key.isalpha():
            result.append({"char": key, "num": val})

    result.sort(reverse=True, key=sort_on)
    ordered_characters = ""
    for item in result:
        ordered_characters += f"{item['char']}: {item['num']}\n"
    return ordered_characters