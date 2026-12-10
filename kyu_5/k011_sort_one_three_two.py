"""
Sort - one, three, two

Hey You !
Sort these integers for me ...

By name ...

Do it now !

Input
Range is 0-999

There may be duplicates

The array may be empty

Example
Input: 1, 2, 3, 4
Equivalent names: "one", "two", "three", "four"
Sorted by name: "four", "one", "three", "two"
Output: 4, 1, 3, 2
Notes
Don't pack words together:
e.g. 99 may be "ninety nine" or "ninety-nine"; but not "ninetynine"
e.g 101 may be "one hundred one" or "one hundred and one"; but not "onehundredone"
Don't fret about formatting rules, because if rules are consistently applied it has no effect anyway:
e.g. "one hundred one", "one hundred two"; is same order as "one hundred and one", "one hundred and two"
e.g. "ninety eight", "ninety nine"; is same order as "ninety-eight", "ninety-nine"
"""

ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
TEENS = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
         "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]


def to_words(n):
    if n == 0:
        return "zero"
    parts = []
    if n >= 100:
        parts.append(f"{ONES[n // 100]} hundred")
        n %= 100
    if n >= 20:
        t, o = divmod(n, 10)
        parts.append(TENS[t] + (f"-{ONES[o]}" if o else ""))
    elif n >= 10:
        parts.append(TEENS[n - 10])
    elif n > 0:
        parts.append(ONES[n])
    return " ".join(parts)


def sort_by_name(arr):
    return sorted(arr, key=to_words)


assert sort_by_name([8, 8, 9, 9, 10, 10]) == [8, 8, 9, 9, 10, 10]
assert sort_by_name([1, 2, 3, 4]) == [4, 1, 3, 2]
assert sort_by_name([9, 99, 999]) == [9, 999, 99]
assert sort_by_name([0, 1, 2, 3]) == [1, 3, 2, 0]
assert sort_by_name([]) == []
assert sort_by_name([8, 8, 9, 9, 10, 10]) == [8, 8, 9, 9, 10, 10]
assert sort_by_name([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]) == [8, 18, 11, 15, 5, 4,
                                                                                                    14, 9, 19, 1, 7, 17,
                                                                                                    6, 16, 10, 13, 3,
                                                                                                    12, 20, 2, 0]
assert sort_by_name([99, 100, 200, 300, 999]) == [999, 99, 100, 300, 200]
