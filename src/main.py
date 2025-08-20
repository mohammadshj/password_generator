from abc import ABC, abstractmethod
import random
import string
import nltk



class PasswordGenerator(ABC):

    def __init__(self, length):
        self.length = length

    @abstractmethod
    def generate(self):
        pass


class RandomGenerator(PasswordGenerator):
    def __init__(self, length, digits = False, symbols = False):
        super().__init__(length)
        self.digits = digits
        self.symbols = symbols
        self.characters = string.ascii_letters
    def generate(self):
        if self.digits:
            self.characters += string.digits
        if self.symbols:
            self.characters += string.punctuation

        return "".join([random.choice(self.characters) for _ in range (self.length)])


class MemorableGenerator(PasswordGenerator):
    def __init__(self, length, separator = "-"):
        super().__init__(length)
        self.separator = separator

    def generate(self):
        vocabulary = nltk.corpus.words.words()
        words = [random.choice(vocabulary) for _ in range(self.length)]
        return self.separator.join(words)




class PinGenerator(PasswordGenerator):
    def generate(self):
        return "".join([random.choice(string.digits) for _ in range(self.length)])



# p1 = PinGenerator(9999999)
# u1 = p1.generate()
# print(u1)
#
# r1 = RandomGenerator(10, True, True)
# u2 = r1.generate()
# print(u2)

m1 = MemorableGenerator(22)
u3 = m1.generate()
print(u3)


