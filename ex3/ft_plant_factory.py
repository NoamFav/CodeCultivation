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
        self._height = round(self._height, 1)

    def age(self, days: int) -> None:
        self._age += days


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    plants: list[Plant] = [
        Plant("Lilith", 10, 10),
        Plant("Roses", 20, 10),
        Plant("Golden apple", 312, 323912),
        Plant("Lily of the Valley", 49, 21),
        Plant("Tulips", 32, 32),
    ]
    for plant in plants:
        print("Created:", end=" ")
        plant.show()
