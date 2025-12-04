from stats import word_count, char_count

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()
  
def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    
    num_words = word_count(text)
    print(f"Found {num_words} total words.")
    
    chars = char_count(text)
    print(chars)

main()