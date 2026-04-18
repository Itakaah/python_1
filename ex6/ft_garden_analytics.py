class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls: int = 0
            self._age_calls: int = 0
            self._show_calls: int = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, {self._age_calls} age, "
                  f"{self._show_calls} show")

    def __init__(
        self, name: str, height: float, age: int, growth_rate: float = 0.8
    ) -> None:
        self._name = name
        self._height = height if height >= 0 else 0.0
        self._age = age if age >= 0 else 0
        self._growth_rate = growth_rate
        self._stats = Plant.Stats()

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = age
            print(f"Age updated: {age} days")

    def show(self) -> None:
        print(f"{self._name}: {round(self._height, 1)}cm, "
              f"{self._age} days old")
        self._stats._show_calls += 1

    def grow(self) -> None:
        self._height += self._growth_rate
        self._stats._grow_calls += 1

    def age_one_day(self) -> None:
        self._age += 1
        self._stats._age_calls += 1

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous_plant(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, color: str
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.color = color
        self._blooming = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self._blooming:
            print(f" {self._name} is blooming beautifully!")
        else:
            print(f" {self._name} has not bloomed yet")

    def bloom(self) -> None:
        self._blooming = True


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls: int = 0

        def display(self) -> None:
            super().display()
            print(f" {self._shade_calls} shade")

    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.trunk_diameter = trunk_diameter
        self._stats: Tree.Stats = Tree.Stats()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {round(self.trunk_diameter, 1)}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of "
            f"{round(self._height, 1)}cm long and "
            f"{round(self.trunk_diameter, 1)}cm wide."
        )
        self._stats._shade_calls += 1


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, harvest_season: str
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def age_one_day(self) -> None:
        super().age_one_day()


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age: int,
        growth_rate: float, color: str
                ) -> None:
        super().__init__(name, height, age, growth_rate, color)
        self.seeds = 0

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")

    def bloom(self) -> None:
        super().bloom()
        self.seeds = 42


def display_plant_stats(plant: Plant) -> None:
    plant._stats.display()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")
    print()
    print("=== Flower")
    flower: Flower = Flower("Rose", 15.0, 10, 0.8, "red")
    flower.show()
    print(f"[statistics for {flower._name}]")
    flower._stats.display()
    print("[asking the rose to grow and bloom]")
    flower.grow()
    flower.bloom()
    flower.show()
    print(f"[statistics for {flower._name}]")
    flower._stats.display()
    print()
    print("=== Tree")
    tree: Tree = Tree("Oak", 200.0, 365, 1, 5.0)
    tree.show()
    print(f"[statistics for {tree._name}]")
    tree._stats.display()
    print("[asking the oak to produce shade]")
    tree.produce_shade()
    print(f"[statistics for {tree._name}]")
    tree._stats.display()
    print()
    print("=== Seed")
    seed: Seed = Seed("Sunflower", 80.0, 45, 0.5, "yellow")
    seed.show()
    print("[make sunflower grow, age and bloom]")
    seed.age_one_day()
    seed.grow()
    seed.bloom()
    seed.show()
    print(f"[statistics for {seed._name}]")
    seed._stats.display()
    print()
    print("=== Anonymous")
    anonymous: Plant = Plant.anonymous_plant()
    anonymous.show()
    print("[statistics for Unknown plant]")
    anonymous._stats.display()


if __name__ == "__main__":
    main()
