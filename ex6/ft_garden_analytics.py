class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def __str__(self) -> str:
            return (
                f"Stats: {self._grow} grow, {self._age} age, {self._show} show"
            )

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def display(self) -> None:
            print(self)

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = (
            float(height) if self._validate(height, "Height") else 0.0
        )
        self._age = age if self._validate(age, "Age") else 0
        self._stats = Plant._Stats()

    def __str__(self) -> str:
        return f"{self._name}: {self._height}cm, {self._age} days old"

    def show(self) -> None:
        self._stats.add_show()
        print(self)

    def grow(self, rate: float) -> bool:
        self._stats.add_grow()
        if self._validate(rate, "Height"):
            self._height = round(self._height + rate, 1)
            return True
        return False

    def age(self, days: int) -> bool:
        self._stats.add_age()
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

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0, 0)

    def show_stats(self) -> None:
        self._stats.display()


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
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def __str__(self) -> str:
            return f"{super().__str__()}\n{self._shade} shade"

        def add_shade(self) -> None:
            self._shade += 1

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self._stats: Tree._TreeStats = Tree._TreeStats()

    def __str__(self) -> str:
        return f"{super().__str__()}\nTrunk diameter: {self.trunk_diameter}cm"

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of {self._height}cm"
            f" long and {self.trunk_diameter}cm wide"
        )
        self._stats.add_shade()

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


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_stats()


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        bloomed: bool = False,
    ) -> None:
        super().__init__(name, height, age, color, bloomed)
        self._seed = 42 if bloomed else 0

    def __str__(self) -> str:
        return f"{super().__str__()}\nSeeds: {self._seed}"

    def bloom(self) -> None:
        super().bloom()
        self._seed = 42


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    for days in (30, 400):
        print(
            f"Is {days} days more than a year? -> "
            f"{Plant.is_older_than_year(days)}"
        )

    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    display_stats(rose)

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5.0)
    oak.show()
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)

    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)

    print("=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    display_stats(unknown)
