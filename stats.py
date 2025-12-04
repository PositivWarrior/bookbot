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
        