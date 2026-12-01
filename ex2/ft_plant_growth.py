class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age

    def __str__(self) -> str:
        return f"{self._name}: {self._height}cm, {self._age} days old"

    def show(self) -> None:
        print(self)

    def grow(self, rate: float) -> None:
        self._height += rate
        self._height = round(self._height, 2)

    def age(self, days: int) -> None:
        self._age += days


def grow_age(plant: Plant, rate: float, days: int = 7) -> None:
    plant.show()
    start = plant._height
    for i in range(days):
        print(f"=== Day {i + 1} ===")
        plant.grow(rate)
        plant.age(1)
        plant.show()
    print(f"Growth this week: {round(plant._height - start, 1)}cm")


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")
    plants: list[Plant] = [
        Plant("Lilith", 10, 10),
        Plant("Roses", 20, 10),
        Plant("Golden apple", 312, 323912),
    ]
    grow_age(plants[0], 0.2)
