class Plant:

    def __init__(self, name: str, height: float, a: int, gr: int) -> None:
        self._name = name.capitalize()
        self._growth = gr
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(a)

    def show(self) -> None:
        print("{}: {}cm, {} days old".format(
            self._name,
            self.get_height(),
            self.get_age()))

    def grow(self) -> None:
        self.set_height(self.get_height() + self._growth)

    def age(self, days: int) -> None:
        for i in range(days):
            self.set_age(self.get_age()+1)
            self.grow()
            print("=== Day {} ===".format(i))
            self.show()
        print("gr this week: {}cm".format(self._growth * days))

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print("{}: Error, height can't be negative".format(self._name))
        else:
            self._height = new_height

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print("{}: Error, age can't be negative".format(self._name))
        else:
            self._age = new_age


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("rose", 15.0, 10, 1)

    print("Plant created: ", end="")
    rose.show()
    print()

    rose.set_height(25.0)
    rose.set_age(30)
    rose.show()
    print()

    rose.set_height(-12)
    rose.set_age(-24)

    print("Current state: ", end="")
    rose.show()
