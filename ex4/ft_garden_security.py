class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = (
            float(height) if self._validate(height, "Height") else 0.0
        )
        self._age = age if self._validate(age, "Age") else 0

    def __str__(self) -> str:
        return f"{self._name}: {self._height}cm, {self._age} days old"

    def show(self) -> None:
        print(self)

    def grow(self, rate: float) -> None:
        if self._validate(rate, "Height"):
            self._height = round(self._height + rate, 1)

    def age(self, days: int) -> None:
        if self._validate(days, "Age"):
            self._age += days

    @property
    def name(self) -> str:
        return self._name

    def _validate(self, value: float, name: str) -> bool:
        if value < 0:
            print(f"{self._name}: Error, {name} can't be negative ({value})")
            print(f"{name} update rejected")
            return False
        return True

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> bool:
        if self._validate(height, "Height"):
            self._height = float(height)
            return True
        return False

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> bool:
        if self._validate(age, "Age"):
            self._age = age
            return True
        return False


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant = Plant("Lilith", 20, 1210)
    print(f"Plant created: {plant}")
    print()
    if plant.set_height(25.0):
        print(f"Height updated: {plant.get_height()}cm")
    if plant.set_age(30):
        print(f"Age updated: {plant.get_age()} days old")
    print()
    plant.set_height(-21)
    plant.set_age(-10)
    print()
    print(f"Current state: {plant}")
