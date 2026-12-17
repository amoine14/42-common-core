class Plant():

    def __init__(self, name: str, height: int, a: int, growth: int):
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
    print("=== Garden Plant Growth ===")
    rose = Plant("rose", 23, 34, 1)
    rose.show()
    rose.age(7)
