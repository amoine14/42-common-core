class Plant:

    def __init__(self, name: str, height: float, a: int, growth: int) -> None:
        self.name = name.capitalize()
        self.__height = 0
        self.__a = 0
        self.set_height(height)
        self.set_age(a)
        self.growth = growth

    def show(self) -> None:
        print("{}: {}cm, {} days old".format(self.name, self.get_height(), self.get_age()))

    def grow(self) -> None:
        self.set_height(self.get_height() + self.growth)

    def age(self, days: int) -> None:
        for i in range(days):
            self.set_age(self.get_age()+1)
            self.grow()
            print("=== Day {} ===".format(i))
            self.show()
        print("Growth this week: {}cm".format(self.growth * days))
    
    def get_height(self) -> float:
        return self.__height
    
    def get_age(self) -> int:
        return self.__a

    def set_height(self, new_height: float) -> None:
        if (new_height < 0):
            print("{}: Error, height can't be negative".format(self.name))
        else:
            self.__height = new_height

    def set_age(self, new_age: int) -> None:
        if (new_age < 0):
            print("{}: Error, age can't be negative".format(self.name))
        else:
            self.__a = new_age


if __name__ == "__main__":
    rose = Plant("rose", -12, -24, 1)