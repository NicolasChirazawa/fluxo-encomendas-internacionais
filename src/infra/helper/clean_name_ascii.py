SPECIAL_LETTERS = {
    "Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U",
    "Â": "A", "Ê": "E", "Î": "I", "Ô": "O", "Û": "U",
    "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
    "â": "a", "ê": "e", "î": "i", "ô": "o", "û": "u",
}

def clean_name_ascii (text):
    word = ""

    for letter in text:
        
        letter = SPECIAL_LETTERS.get(letter, letter)
        num_letter = ord(letter)

        if num_letter == 32:
            word += "_"
        elif num_letter == 45:
            word += "-"
        elif (
            (num_letter >= 48 and num_letter <= 57) or
            (num_letter >= 65 and num_letter <= 90) or
            (num_letter >= 97 and num_letter <= 122)
        ):
            word += letter

    return word
