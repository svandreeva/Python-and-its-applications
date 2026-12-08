from abc import ABC, abstractmethod
class Unit(ABC):
    def __init__(self, field):
        self.field = field
        self.pos = (0, 0)
        self.icon = '^'
        self.score = 0
        self.lives = 3

    @abstractmethod
    def move(self, command):
        pass

    @abstractmethod
    def jumper(self, command):
        pass

    def interact(self):
        x, y = self.pos
        cell = self.field.matrix[y][x]

        if cell == '*':
            self.lives -= 1
            print(f"Ловушка, -1 жизнь! Жизни: {self.lives}")
        elif cell == '$':
            self.score += 10
            print(f"Бонус, +10 монет! Счёт: {self.score}")
        elif cell == '+':
            if self.lives < 3:
                self.lives += 1
                print(f"Аптечка, +1 жизнь! Жизни: {self.lives}")
            else:
                print(f"Аптечка подобрана, но жизней уже максимум(3)")

        # Заменяем клетку на пустую
        self.field.matrix[y][x] = '_'

    def out(self):
        for i in range(self.field.size[1]):
            line = ''
            for j in range(self.field.size[0]):
                if (j, i) == self.pos:
                    line += self.icon + ' '
                else:
                    line += self.field.matrix[i][j] + ' '
            print(line)

class Rook(Unit):  # Ладья
    def __init__(self, field):
        super().__init__(field)
        self.icon = 'Л'

    def move(self, command):
        x, y = self.pos
        new_x, new_y = x, y
        if command in {'w', 'W', 'ц', 'Ц'}:  # вверх
            new_y -= 1
        elif command in {'s', 'S', 'ы', 'Ы'}:  # вниз
            new_y += 1
        elif command in {'d', 'D', 'в', 'В'}:  # вправо
            new_x += 1
        elif command in {'a', 'A', 'ф', 'Ф'}:  # влево
            new_x -= 1

        # Проверяем границы и препятствие
        if 0 <= new_x < self.field.size[0] and 0 <= new_y < self.field.size[1]:
            if self.field.matrix[new_y][new_x] != '0':
                self.pos = (new_x, new_y)
                self.interact()
            else:
                print("На пути препятствие!")

    def jumper(self, command):
        x, y = self.pos
        new_x, new_y = x, y
        if command in {'ww', 'WW', 'цц', 'ЦЦ'}:  # command in {'w','up'}
            new_y -= 2
        if command in {'ss', 'SS', 'ыы', 'ЫЫ'}:
            new_y += 2
        if command in {'dd', 'DD', 'вв', 'ВВ'}:
            new_x += 2
        if command in {'aa', 'AA', 'фф', 'ФФ'}:
            new_x -= 2

        # проверяем границы и препятствие
        if 0 <= new_x < self.field.size[0] and 0 <= new_y < self.field.size[1]:
            if self.field.matrix[new_y][new_x] != '0':
                self.pos = (new_x, new_y)
                self.interact()
            else:
                print("На пути препятствие!")

class Horse(Unit):  # Конь
    def __init__(self, field):
        super().__init__(field)
        self.icon = 'K'

    def move(self, command):
        x, y = self.pos
        new_x, new_y = x, y
        # Движение коня
        if command in {'wd', 'WD', 'цв', 'ЦВ'}:  # Вверх 2 и вправо 1
            new_x += 1
            new_y -= 2
        elif command in {'wa', 'WA', 'цф', 'ЦФ'}:  # Вверх 2 и влево 1
            new_x -= 1
            new_y -= 2
        elif command in {'sd', 'SD', 'ыв', 'ЫВ'}:  # Вниз 2 и вправо 1
            new_x += 1
            new_y += 2
        elif command in {'sa', 'SA', 'ыф', 'ЫФ'}:  # Вниз 2 и влево 1
            new_x -= 1
            new_y += 2
        elif command in {'dw', 'DW', 'вц', 'ВЦ'}:  # Вправо 2 и вверх 1
            new_x += 2
            new_y -= 1
        elif command in {'ds', 'DS', 'вы', 'ВЫ'}:  # Вправо 2 и вниз 1
            new_x += 2
            new_y += 1
        elif command in {'aw', 'AW', 'фц', 'ФЦ'}:  # Влево 2 и вверх 1
            new_x -= 2
            new_y -= 1
        elif command in {'as', 'AS', 'фы', 'ФЫ'}:  # Влево 2 и вниз 1
            new_x -= 2
            new_y += 1

        # проверяем границы и препятствие
        if 0 <= new_x < self.field.size[0] and 0 <= new_y < self.field.size[1]:
            if self.field.matrix[new_y][new_x] != '0':
                self.pos = (new_x, new_y)
                self.interact()
            else:
                print("На пути препятствие!")

    def jumper(self, command):
        return 0

class Bishop(Unit):  # Слон
    def __init__(self, field):
        super().__init__(field)
        self.icon = 'С'

    def move(self, command):
        x, y = self.pos
        new_x, new_y = x, y
        if command in {'wa', 'WA', 'цф', 'ЦФ'}:  # вверх-влево
            new_x -= 1
            new_y -= 1
        elif command in {'sd', 'SD', 'ыв', 'ЫВ'}:  # вниз-вправо
            new_x += 1
            new_y += 1
        elif command in {'wd', 'WD', 'цв', 'ЦВ'}:  # вверх-вправо
            new_x += 1
            new_y -= 1
        elif command in {'sa', 'SA', 'ыф', 'ЫФ'}:  # вниз-влево
            new_x -= 1
            new_y += 1

        # Проверяем границы и препятствие
        if 0 <= new_x < self.field.size[0] and 0 <= new_y < self.field.size[1]:
            if self.field.matrix[new_y][new_x] != '0':
                self.pos = (new_x, new_y)
                self.interact()
            else:
                print("На пути препятствие!")

    def jumper(self, command):
        x, y = self.pos
        new_x, new_y = x, y
        if command in {'wa2', 'WA2', 'цф2', 'цф2'}:  # вверх-влево
            new_x -= 2
            new_y -= 2
        elif command in {'sd2', 'SD2', 'ыв2', 'ЫВ2'}:  # вниз-вправо
            new_x += 2
            new_y += 2
        elif command in {'wd2', 'WD2', 'цв2', 'ЦВ2'}:  # вверх-вправо
            new_x += 2
            new_y -= 2
        elif command in {'sa2', 'SA2', 'ыф2', 'ЫФ2'}:  # вниз-влево
            new_x -= 2
            new_y += 2

        if 0 <= new_x < self.field.size[0] and 0 <= new_y < self.field.size[1]:
            if self.field.matrix[new_y][new_x] != '0':
                self.pos = (new_x, new_y)
                self.interact()
            else:
                print("На пути препятствие!")