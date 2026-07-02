def is_palindrome(text):
    """Return True if text reads the same forwards and backwards, ignoring case and spaces."""
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def reverse_words(text):
    """Return the words of text in reverse order, joined by a single space."""
    return " ".join(text.split()[::-1])


def count_vowels(text):
    """Return the number of vowels (a, e, i, o, u) in text, case-insensitive."""
    return sum(1 for ch in text.lower() if ch in "aeiou")
