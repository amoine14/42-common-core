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


class Flower(Plant):

    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                color: str,
                growth: int = 1) -> None:
        super().__init__(name, height, age, growth)
        self._color = color
        self._blooming = False

    def bloom(self) -> None:
        self._blooming = True

    def show(self) -> None:
        super().show()
        print("Color: {}".format(self._color))

        if self._blooming:
            print("{} is blooming!".format(self._name))
        else:
            print("{} has not bloomed yet".format(self._name))


class Tree(Plant):

    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                trunk_diameter: float,
                growth: int) -> None:
        super().__init__(name, height, age, growth)
        self._trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print("Tree {} produces a shade of {}cm long and {}cm wide.".format(
            self._name,
            self.get_height(),
            self._trunk_diameter))

    def show(self) -> None:
        super().show()
        print("Trunk diameter: {}cm".format(self._trunk_diameter))


class Vegetable(Plant):
    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                harvest_season: str,
                growth: int = 1) -> None:
        super().__init__(name, height, age, growth)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 1

    def show(self) -> None:
        super().show()
        print("Harvest season: {}\nNutritional value: {}".format(
            self._harvest_season,
            self._nutritional_value))


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    rose = Flower("rose", 43, 54, "rouge", 2)
    chene = Tree("chene", 434, 325, 64, 11)
    carotte = Vegetable("carrot", 13, 3, "April", 1)

    rose.show()
    rose.bloom()
    rose.show()

    chene.show()
    chene.produce_shade()

    carotte.show()
    carotte.age(7)
    carotte.show()
