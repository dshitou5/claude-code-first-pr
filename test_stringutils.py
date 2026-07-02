from stringutils import is_palindrome, reverse_words, count_vowels


def test_is_palindrome_true():
    assert is_palindrome("racecar")
    assert is_palindrome("nurses run")


def test_is_palindrome_false():
    assert not is_palindrome("hello")


def test_reverse_words():
    assert reverse_words("the quick brown fox") == "fox brown quick the"


def test_count_vowels():
    assert count_vowels("hello world") == 3
    assert count_vowels("HELLO") == 2
    assert count_vowels("xyz") == 0
