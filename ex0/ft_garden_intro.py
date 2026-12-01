def garden_intro(name: str, plant: str, height: int, age: int) -> None:
    print(f"=== Welcome to {name} ===")
    print(f"Plant: {plant}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print("=== End of Program ===")


if __name__ == "__main__":
    name: str = "Eden"
    plant: str = "Lilith"
    height: int = 23
    age: int = 1231
    garden_intro(name, plant, height, age)
