class Plant:
    def __init__(
        self, name: str, height: float, age: int, growth_rate: float = 0.8
    ) -> None:
        self._name = name
        self._height = height if height >= 0 else 0.0
        self._age = age if age >= 0 else 0
        self._growth_rate = growth_rate

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(height)
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm,"
              f"{self._age} days old")

    def grow(self) -> None:
        self._height += self._growth_rate

    def age_one_day(self) -> None:
        self._age += 1


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()

    print()
    rose.set_height(25)
    rose.set_age(30)

    print()
    rose.set_height(-5)
    rose.set_age(-3)

    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
