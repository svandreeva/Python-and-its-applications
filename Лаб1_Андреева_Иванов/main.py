from field import *
from unit import *

field = Field((10, 10))

print("Выберите фигуру: 1 - Ладья, 2 - Конь, 3 - Слон")
choice = input()

if choice == '1':
    player = Rook(field)
elif choice == '2':
    player = Horse(field)
elif choice == '3':
    player = Bishop(field)
else:
    print("Неправильный выбор!")
    exit()

player.out()
print('//' * field.size[0])

command = input("Введите команду движения или exit для выхода: ")
while command != 'exit' and player.lives > 0:
    player.move(command)
    player.jumper(command)
    player.out()
    if player.lives == 0:
        print(f"GAME OVER!!! Вы потеряли все жизни. Монет заработано: {player.score}")

    print('//' * field.size[0])
    command = input("Введите команду движения или exit для выхода: ")
