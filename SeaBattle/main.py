from ZaharPythonLearn.SeaBattle.field import Field

game_field = Field(10, [3, 4])

while not game_field.is_game_over():
    game_field.print()
    try:
        pos = int(input("Введите ячейку: "))
        game_field.shoot(pos)
    except ValueError as e:
        print("Некорректный ввод!")
    except Exception as e:
        print(f"Неизвестная ошибка: {e}")
    
print("Игра окончена!")

