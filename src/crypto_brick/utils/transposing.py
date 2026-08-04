from crypto_brick.utils.constants import ALPH

def splitEveryN(text: str, n: int) -> list[str]:
    """
    Splits the text into groups with characters picked every `n`.

    Useful for checking the index of coincidence.

    **Example:**

    ```python
    splitEveryN("123123123", 3) # ["111", "222", "333"]
    ```

    """
    result = []
    for i in range(n):
        result.append("")
    
    for index, letter in enumerate(text):
        result[index % n] += letter
    
    return result

def splitByCount(text: str, count: int) -> list[str]:
    """
    Splits the `text` into an array of items of length `count`

    e.g. 
    ```python
    splitByCount("123456", 2) # ["12", "34", "56"]
    ```
    """
    result = []
    temp = ""
    for letter in text:
        if len(temp) == count:
            result.append(temp)
            temp = ""
        temp += letter
    if temp != "":
        result.append(temp)
    return result


def generateGrid(key: str, start_from_a: bool = True, vertical_grid: bool = False, skipped_letter: str = "J") -> list[list[str]]:
    """
    Turns a key into a playfair grid in the form of a list of 5 lists of strings.

    For example the key of `ab` ->
    ```python
    [
        ['a', 'b', 'c', 'd, 'e'],
        ['f', 'g', 'h', 'i', 'k'],
        ['l', 'm', 'n', 'o', 'p'],
        ['q', 'r', 's', 't', 'u'],
        ['v', 'w', 'x', 'y', 'z']
    ]
    ```

    Args:
        start_from_a (bool): whether the grid should start back at `a` after the keyword, or continue where the last keyword letter ended
        vertical_grid (bool): whether the grid should be written out as columns instead of as rows
        skipped_letter (str): the letter that should be excluded from the 5x5 grid

    """

    grid = []
    temp_row = []
    temp_existing_letters = []

    for letter in key:
        if len(temp_row) == 5:
            grid.append(temp_row)
            temp_row = []

        # Skip duplicates
        if letter in temp_existing_letters:
            continue

        temp_row.append(letter)
        temp_existing_letters.append(letter)

    if len(temp_row) == 5:
            grid.append(temp_row)
            temp_row = []

    if start_from_a:
        shifted_alph = ALPH
    else:
        shifted_alph = ""
        for letter in ALPH:
            shifted_alph += ALPH[(ALPH.index(letter)+ALPH.index(temp_existing_letters[-1])) % 26]

    # TODO: Fix this shit-ass duplication
    for letter in shifted_alph:

        if letter in temp_existing_letters:
            continue

        if letter == skipped_letter:
            continue

        if len(temp_row) == 5:
            grid.append(temp_row)
            temp_row = []

        # Skip duplicates
        if letter in temp_existing_letters:
            continue

        temp_row.append(letter)
        temp_existing_letters.append(letter)

    grid.append(temp_row)

    if vertical_grid:
        # Flip grid to be vertical 
        grid = list(map(list, zip(*grid)))
    
    return grid