import string


class Alphabet:
    def __init__(self, lang, letters):
        self.lang = lang
        self.letters = list(letters)

    def print(self):
        print(" ".join(self.letters))

    def letters_num(self):
        return len(self.letters)


class EngAlphabet(Alphabet):
    _letters_num = 26

    def __init__(self):
        super().__init__("En", string.ascii_uppercase)

    def is_en_letter(self, letter):
        return letter.upper() in self.letters

    def letters_num(self):
        return EngAlphabet._letters_num

    @staticmethod
    def example():
        return "The quick brown fox jumps over the lazy dog."


if __name__ == "__main__":
    eng = EngAlphabet()

    eng.print()
    print("Кількість літер:", eng.letters_num())
    print("Чи належить 'F' англійському алфавіту:", eng.is_en_letter("F"))
    print("Чи належить 'Щ' англійському алфавіту:", eng.is_en_letter("Щ"))
    print("Приклад тексту:", EngAlphabet.example())
