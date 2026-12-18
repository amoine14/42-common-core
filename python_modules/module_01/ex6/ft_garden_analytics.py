class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def increment_grow(self) -> None:
            self._grow_calls += 1

        def increment_show(self) -> None:
            self._show_calls += 1

        def increment_age(self) -> None:
            self._age_calls += 1

        def show_stats(self) -> None:
            print("Stats: {} grow, {} age, {} show".format(
                self._grow_calls,
                self._age_calls,
                self._show_calls))

    def __init__(self, name: str, height: float, a: int, gr: int) -> None:
        self._name = name.capitalize()
        self._growth = gr
        self._height = 0.0
        self._age = 0
        self.set_height(height)
        self.set_age(a)
        self._stats = Plant.Stats()

    def show(self) -> None:
        print("{}: {}cm, {} days old".format(
            self._name,
            self.get_height(),
            self.get_age()))
        self._stats.increment_show()

    def grow(self) -> None:
        self.set_height(self.get_height() + self._growth)
        self._stats.increment_grow()

    def age(self, days: int) -> None:
        self.set_age(self.get_age() + days)
        self._stats.increment_age()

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

    def show_stats(self) -> None:
        self._stats.show_stats()

    @staticmethod
    def is_year_old(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Anonymous", 0.0, 0, 1)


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
        self._shade_calls = 0

    def produce_shade(self) -> None:
        print("Tree {} produces a shade of {}cm long and {}cm wide.".format(
            self._name,
            self.get_height(),
            self._trunk_diameter))
        self._shade_calls += 1

    def show(self) -> None:
        super().show()
        print("Trunk diameter: {}cm".format(self._trunk_diameter))

    def show_stats(self) -> None:
        super().show_stats()
        print("{} shade".format(self._shade_calls))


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


class Seed(Flower):
    def __init__(
                self,
                name: str,
                height: float,
                age: int,
                color: str,
                growth: int = 1) -> None:
        super().__init__(name, height, age, color, growth)
        self._seed_count = 0

    def bloom(self) -> None:
        super().bloom()
        self._seed_count = 10

    def show(self) -> None:
        super().show()
        print("Seeds: {}".format(self._seed_count))


def show_stats(plante: Plant) -> None:
    plante.show_stats()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    rose = Flower("rose", 43, 54, "rouge", 2)
    chene = Tree("chene", 434, 325, 64, 11)
    carotte = Vegetable("carrot", 13, 3, "April", 1)
    unknown = Plant.anonymous()
    seed = Seed("rose", 43, 54, "rouge", 2)

    rose.show()
    rose.bloom()
    rose.show()

    chene.show()
    chene.produce_shade()

    carotte.show()
    carotte.age(7)
    carotte.grow()
    carotte.show()

    unknown.show()
    show_stats(carotte)
