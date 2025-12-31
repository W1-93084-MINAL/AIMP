text = """Python is a high-level, general-purpose programming language. Its design philosophy emphasizes code readability with the use of significant indentation. Python is dynamically typed and garbage-collected. It supports multiple programming paradigms, including structured, object-oriented and functional programming."""

text = text.lower()

letter_count = {}

for ch in text:
    if ch.isalpha(): 
        letter_count[ch] = letter_count.get(ch, 0) + 1

for letter, count in sorted(letter_count.items()):
    print(f"{letter}: {count}")