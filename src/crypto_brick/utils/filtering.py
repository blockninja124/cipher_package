from crypto_brick.utils.constants import ALPH

def cleanText(text: str) -> str:
    """
    Removes all non-alphabetic characters from the text
    """
    result = ""
    for letter in text:
        if letter.upper() in ALPH:
            result += letter
    return result