def words_counter(f_contents):
    num_words = len(f_contents.split())
    return num_words

def character_counter(f_contents: str) -> dict[str, int]:
    character_dict = {}
    for c in f_contents:
        lower_letter = c.lower()
        if lower_letter not in character_dict:
            character_dict[lower_letter] = 1
        else:
            character_dict[lower_letter] += 1
    return character_dict

def sort_on(charac_tuple: tuple[str, int]) -> int:
    return charac_tuple[1]

def chars_dict_to_sorted_list(character_dict: dict[str, int]) -> list[tuple[str, int]]:
    dict_list = []
    for c_count in character_dict:
        dict_list.append((c_count, character_dict[c_count]))
    sorted_list = sorted(dict_list, reverse=True, key=sort_on)
    return sorted_list
