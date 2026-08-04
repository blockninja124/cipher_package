from itertools import product
from crypto_brick.utils.constants import ALPH, ENG_IOC
from crypto_brick.ciphers.caeser import decryptCaeser, encryptCaeser
from crypto_brick.utils.counting import getIOC, getLetterOffset, getMostFrequentLetter
from crypto_brick.utils.filtering import cleanText
from crypto_brick.utils.transposing import splitEveryN

def decryptVigenere(text: str, key: str) -> str:
    result = ""
    for index, letter in enumerate(text):
        result += decryptCaeser(ALPH.index(key[index % len(key)].upper()), letter)
    return result

def encryptVigenere(text: str, key: str) -> str:
    result = ""
    for index, letter in enumerate(text):
        result += encryptCaeser(ALPH.index(key[index % len(key)].upper()), letter)
    return result

def _getKeyLength(text: str, max_length: int = 10) -> int:
    best_length = -1
    best_diff = 1000

    for key_length in range(2, max_length):
        columns = splitEveryN(cleanText(text), key_length)
        ioc = 0.0
        for col in columns:
            ioc += getIOC(col)
        ioc = ioc / len(columns)
        
        diff = abs(ENG_IOC - ioc)
        if diff < best_diff:
            best_diff = diff
            best_length = key_length
    
    return best_length

def crackVigenere(cipher_text: str) -> str:
    cipher_text = cleanText(cipher_text.upper())
    
    length = _getKeyLength(cipher_text)
    columns = splitEveryN(cipher_text, length)
    options = []
    for col in columns:
        temp = []
        for i in range(0, 4):
            print(getLetterOffset(getMostFrequentLetter(col, i)))
            temp.append(ALPH[getLetterOffset(getMostFrequentLetter(col, i))])
            print(temp)
        options.append(temp)

    result = [''.join(p) for p in product(*options)]
    
    best_plain = ""
    best_diff = 1000
    
    for index, key in enumerate(result):
        print(f"{index}/{len(result)}", end="\r")
        plaintext = decryptVigenere(cipher_text, key)
        ioc = getIOC(plaintext)

        diff = abs(ENG_IOC - ioc)
        if diff < best_diff:
            best_diff = diff
            best_plain = plaintext
        
    return best_plain