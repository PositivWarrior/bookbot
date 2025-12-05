def word_count(text):
    words = text.split()
    return len(words)

def char_count(text) -> dict:
    chars = {}
    lowered = text.lower()
    
    for ch in lowered:
        if ch in chars:
            chars[ch] += 1
        else:
            chars[ch] = 1
    return chars
        
def sort_on_char_count(items):
    return items["num"]

def sort_chars(char_dict):
    char_list = []
    
    for ch, num in char_dict.items():
        char_list.append({"char": ch, "num": num})
        
    char_list.sort(reverse=True, key=sort_on_char_count)
    return char_list