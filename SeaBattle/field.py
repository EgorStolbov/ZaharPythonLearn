from random import randint

class Field:
    VOID = 0
    SHIP = 1
    SHOT = 2

    RECURSION_LIMIT = 100

    def __init__(self, size: int, ship_sizes: list[int]):
        self.size = size
        self.ship_sizes = ship_sizes
        self._generate_field()

    def _generate_field(self, recursion_count: int = 0):
        if recursion_count == Field.RECURSION_LIMIT:
            raise Exception("Невозможно создать поле!")
        self._field = [Field.VOID] * self.size
        for ship_size in self.ship_sizes:
            ship_pos = randint(0, self.size-ship_size)
            ship_place = self._field[ship_pos:ship_pos+ship_size]
            if 1 in ship_place:
                self._generate_field(recursion_count+1)
            else:
                for i in range(ship_size):
                    self._field[ship_pos + i] = Field.SHIP

    def print_full_field(self):
        string_field = []
        for el in self._field:
            string_field.append(str(el))
        print(", ".join(string_field))

    def print(self):
        string_field = []
        for el in self._field:
            if el == 1:
                string_field.append("0")
            else:
                string_field.append(str(el))
        print(", ".join(string_field))

    def shoot(self, pos: int):
        if not (0 <= pos < self.size):
            print("Ячейка не существует!")
            return
        cell_value = self._field[pos]
        if cell_value == Field.VOID:
            print("Вы промазали!")
        elif cell_value == Field.SHIP:
            print("Вы попали!")
        else:
            print("Вы уже стреляли сюда!")
        self._field[pos] = Field.SHOT

    def is_game_over(self) -> bool:
        return 1 not in self._field
