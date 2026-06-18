class Universe:
    def universeMethod(self):
        print("I am Universe")

class Earth(Universe):
    def earthMethod(self):
        print("I am Earth")

class India(Earth):
    def indianMethod(self):
        print("I am India")

person = India()

person.universeMethod()
person.earthMethod()
person.indianMethod()