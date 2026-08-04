import collections
from crypto_brick.utils.constants import ALPH

def getIOC(text: str) -> float:
    """
    Gets the index of coincidence of an english text
    """
    iocTotal = 0.0
    N = len(text)
    for letter in ALPH:
        n = text.count(letter)
        iocTotal += ((n/N) * ((n-1)/(N-1)))
    return iocTotal*26

def getMostFrequentLetter(text: str, bias: int = 0) -> str:
    """
    Gets the most frequent letter in the text.

    `bias` will offset the most-frequent, so a bias 
    of 1 gets the second most frequent letter, 2 the
    third most frequent letter, and so on.
    """
    return collections.Counter(text).most_common(bias+1)[bias][0]

def getLetterOffset(letter: str) -> int:
    """
    Gets the offset of a letter from the letter E.
    Pass in the most popular letter from `getMostFrequentLetter`
    and this function will give you the Caeser key associated
    """
    return ALPH.index(letter.upper()) - ALPH.index("E")