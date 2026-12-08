import random

class Field:
    def __init__(self, size):
        self.size = size
        self.matrix = []
        self.gen()

    def gen(self):
        for i in range(self.size[1]):
            self.matrix.append([])
            for _ in range(self.size[0]):
                rnd = random.randint(1, 100)
                if rnd <= 60:
                    self.matrix[i].append('_')  # пустая клетка
                elif rnd <= 75:
                    self.matrix[i].append('0')  # препятствие
                elif rnd <= 88:
                    self.matrix[i].append('$')  # +монета
                elif rnd <= 92:
                    self.matrix[i].append('+')  # +жизнь
                else:
                    self.matrix[i].append('*')  # ловушка

    def out(self):
        for row in self.matrix:
            line = ''
            for symbol in row:
                line += symbol + ' '
            print(line)