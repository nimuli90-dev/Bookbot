def word_counting(text: str) -> int:
    words = text.split()
    return len(words)

def character_counting(word: str) -> dict[str, int]:
    lowercase = word.lower()
    character_dict = {}
    for char in lowercase:
        if char not in character_dict:
            character_dict[char] = 0
        character_dict[char] += 1
    return character_dict


def sort_on(character: tuple[str, int]) -> int:
    return character[1]

def chars_dict_to_sorted_list(chardict: dict[str, int]) -> list[tuple[str, int]]:
    unsorted_list = []
    for char in chardict:
        unsorted_list.append((char, chardict[char]))
    sorted_list = sorted(unsorted_list, reverse=True, key=sort_on)
    return sorted_list