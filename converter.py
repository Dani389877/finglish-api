def convert(text):
    word_list = list(text)
    word = []

    letters = {
    "ا": "a",
    "آ": "a",
    "ب": "b",
    "پ": "p",
    "ت": "t",
    "ث": "s",
    "ج": "j",
    "چ": "ch",
    "ح": "h",
    "خ": "kh",
    "د": "d",
    "ذ": "z",
    "ر": "r",
    "ز": "z",
    "ژ": "zh",
    "س": "s",
    "ش": "sh",
    "ص": "s",
    "ض": "z",
    "ط": "t",
    "ظ": "z",
    "ع": "a",
    "غ": "gh",
    "ف": "f",
    "ق": "gh",
    "ک": "k",
    "گ": "g",
    "ل": "l",
    "م": "m",
    "ن": "n",
    "و": "v",
    "ه": "h",
    "ی": "y",
    " ": " ",
    "َ": "a",
    "ِ": "e",
    "ُ": "o",
    "؟": "?",
    "!": "!",
    ".": ".",
    "،": ","
    }


    for letter in word_list:
        for persian, english in letters.items():
            if letter == persian:
                word.append(english)

    return "".join(word)