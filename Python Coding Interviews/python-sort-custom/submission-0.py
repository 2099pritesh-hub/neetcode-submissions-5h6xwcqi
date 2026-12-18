from typing import List

def length_of_words(word):
    return len(word)

def abs_value_of_num(number):
    return abs(number)

def sort_words(words: List[str]) -> List[str]:
    words.sort(key=length_of_words, reverse=True)
    return words

def sort_numbers(numbers: List[int]) -> List[int]:
    numbers.sort(key=abs_value_of_num)
    return numbers


# do not modify below this line
print(sort_words(["cherry", "apple", "blueberry", "banana", "watermelon", "zucchini", "kiwi", "pear"]))

print(sort_numbers([1, -5, -3, 2, 4, 11, -19, 9, -2, 5, -6, 7, -4, 2, 6]))
