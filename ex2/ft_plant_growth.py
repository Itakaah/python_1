class Plant:
    def __init__(
        self, name: str, height: float, age: int, growth_rate: float
    ) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growth_rate = growth_rate

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 2)}cm, {self.age} days old")

    def grow(self) -> None:
        self.height += self.growth_rate

    def age_one_day(self) -> None:
        self.age += 1


def simulate_week(plant: Plant) -> None:
    initial_height: float = plant.height
    for day in range(1, 8):
        plant.grow()
        plant.age_one_day()
        print(f"=== Day {day} ===")
        plant.show()
    total_increase: float = round(plant.height - initial_height, 2)
    print(f"Growth this week: {total_increase}cm")


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose: Plant = Plant("Rose", 25.0, 30, 1.5)
    simulate_week(rose)


if __name__ == "__main__":
    main()
