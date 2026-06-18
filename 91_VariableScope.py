class Generator:

    def __init__(self, name, electric, invertor):
        self.name = name #Public
        self.__electric = electric #Private 
        self._invertor = invertor #Protected

    def displayInvertorDetails(self):
        print("Invertor name : ",self.name)
        print("Is Electric : ",self.__electric)
        print("Is Invertor Support : ", self._invertor)

gen1 = Generator("Godzilla", 37, "Yes")

print(gen1.displayInvertorDetails())