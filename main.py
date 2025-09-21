class Reverse:
    def _init_(self, s=""):
        self.s = s

    def reversed_string(self):
        return self.s[::-1]  

word = input("Enter a word: ")

obj = reversed(word)

print("Reversed string:", obj.reversed_string())