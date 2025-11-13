def get_num_words(text):
    words = text.split()
    return len(words)

def get_num_characters(text):
    character_dict = {}
    for char in text:
        curr_char = char.lower()
        if character_dict.get(curr_char) is None:
            character_dict[curr_char] = 1
        else:
            character_dict[curr_char] += 1
    return character_dict

def sort_one_character_by_count(character_dict):
    return character_dict["count"]

def sort_characters_by_count(character_dict:dict):
    list_of_dicts_to_sort = [{"char":char,"count":count} for char,count in character_dict.items()]
    list_of_dicts_to_sort.sort(reverse=True, key=sort_one_character_by_count)
    return list_of_dicts_to_sort
