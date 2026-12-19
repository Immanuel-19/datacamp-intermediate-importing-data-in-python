import re

def word_search(word, text):
    word = word.lower()
    text = text.lower()
    match = re.search(word, text)

    print(match)

    if match:
        return True
    return False

word = 'pork'
text = 'I like to eat apples and bananas.'

print(word_search(word, text))  # Output: True