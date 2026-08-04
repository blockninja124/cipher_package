from crypto_brick.utils.constants import ALPH
from crypto_brick.utils.dictionary import Dictionary
import wordninja

def encryptCaeser(key: int, message: str) -> str:
    message = message.upper()
    result = ""
    for letter in message:
        if letter in ALPH:
            letter_index: int = (ALPH.find(letter) + key) % len(ALPH)
            result = result + ALPH[letter_index]
        else:
            result = result + letter
    return result

def decryptCaeser(key: int, message: str) -> str:
    message = message.upper()
    result = ""
    for letter in message:
        if letter in ALPH:
            letter_index: int = (ALPH.find(letter) - key) % len(ALPH)
            result = result + ALPH[letter_index]
        else:
            result = result + letter
    return result
    
def crackCaeser(message: str) -> str:
    d = Dictionary()
    score = []
    for key in range(0,27):
        true_words = 0
        decryptedWithKey = decryptCaeser(key, message)
        decryptedList = wordninja.split(decryptedWithKey)
        for word in decryptedList:
            if d.check(word) == True:
                true_words = true_words + 1
                continue
            else:
                continue
        score.append([int(true_words), key, wordninja.split(decryptedWithKey)])
    return "".join(str(sorted(score, reverse=True)[0][2]).lower())
