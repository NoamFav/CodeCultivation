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

    def grow(self, rate: float) -> bool:
        if self._validate(rate, "Height"):
            self._height = round(self._height + rate, 1)
            return True
        return False

    def age(self, days: int) -> bool:
        if self._validate(days, "Age"):
            self._age += days
            return True
        return False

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

    def set_height(self, height: float) -> None:
        if self._validate(height, "Height"):
            self._height = float(height)
            print(f"Height updated: {self._height}cm")

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> None:
        if self._validate(age, "Age"):
            self._age = age
            print(f"Age updated: {self._age} days")


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        bloomed: bool = False,
    ) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = bloomed

    def __str__(self) -> str:
        status = (
            "is blooming beautifully!"
            if self._bloomed
            else "has not bloomed yet"
        )
        return (
            f"{super().__str__()}\nColor: {self.color}\n{self._name} {status}"
        )

    def bloom(self) -> None:
        if not self._bloomed:
            self._bloomed = True

    @property
    def color(self) -> str:
        return self._color


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def __str__(self) -> str:
        return f"{super().__str__()}\nTrunk diameter: {self.trunk_diameter}cm"

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of {self._height}cm"
            f" long and {self.trunk_diameter}cm wide"
        )

    @property
    def trunk_diameter(self) -> float:
        return self._trunk_diameter


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int, harvest_season: str
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def __str__(self) -> str:
        return (
            f"{super().__str__()}\n"
            f"Harvest season: {self.harvest_season}\n"
            f"Nutritional value: {self.nutritional_value}"
        )

    def grow(self, rate: float) -> bool:
        if super().grow(rate):
            if rate and rate % 10 == 0:
                self._nutritional_value += 10
            self._nutritional_value += 1
            return True
        return False

    def age(self, days: int) -> bool:
        if super().age(days):
            if days and days % 10 == 0:
                self._nutritional_value += 10
            self._nutritional_value += 1
            return True
        return False

    @property
    def harvest_season(self) -> str:
        return self._harvest_season

    @property
    def nutritional_value(self) -> int:
        return self._nutritional_value


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    flower = Flower("Rose", 20, 30, "Black", False)
    flower.show()
    print("[asking the rose to bloom]")
    flower.bloom()
    flower.show()

    print("=== Tree")
    tree = Tree("Forbidden", 1500, 36500, 130)
    tree.show()
    print("[asking the Forbidden tree to produce shade]")
    tree.produce_shade()

    print("=== Vegetable")
    veg = Vegetable("Apple", 5, 8, "Spring")
    veg.show()
    print("Make apple grow and age for 10 days")
    veg.age(10)
    veg.grow(0.2)
    veg.show()
