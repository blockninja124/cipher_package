class Dictionary:
    def __init__(self):
        with open("dictionary.txt", "r") as file:
            words = file.read().upper().split("\n")[:-1]
        for index, word in enumerate(words):
            words[index] = word.upper()
        self.words = words
    def check(self, word):
        return (word in self.words)

    def add(self, word):
        if not word in self.words:
            self.words.append(word)
            tempList = []
            for w in self.words:
                tempList.append(w.upper()+"\n")
            with open("dictionary.txt", "w") as file:
                file.writelines(sorted(tempList))
    def addList(self, wordList):
        for word in wordList:
            self.add(word)
