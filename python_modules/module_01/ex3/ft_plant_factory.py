class Plant:

    def __init__(self, name: str, height: float, a: int, growth: int) -> None:
        self.name = name.capitalize()
        self.height = height
        self.a = a
        self.growth = growth

    def show(self) -> None:
        print("{}: {}cm, {} days old".format(self.name, self.height, self.a))

    def grow(self) -> None:
        self.height += self.growth

    def age(self, days: int) -> None:
        for i in range(days):
            self.a += 1
            self.grow()
            print("=== Day {} ===".format(i))
            self.show()
        print("Growth this week: {}cm".format(self.growth * days))


if __name__ == "__main__":
    print("=== Plant Factory Output ===")

    garden = [
        Plant("rose", 25.0, 30, 1),
        Plant("oak", 200.0, 365, 12),
        Plant("cactus", 5.0, 90, 3),
        Plant("sunflower", 80.0, 45, 2),
        Plant("fern", 15.0, 120, 4)
    ]

    for plant in garden:
        print("Created: ", end="")
        plant.show()
