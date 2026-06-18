class Smartphone:

    #Constructor
    def __init__(self, device,brand):
        self.device = device
        self.brand = brand

    
    #method of the python class
    def description(self):
        print('Description is ', self.device, self.brand)

phoneObj =  Smartphone("G120", "Samsung")
phoneObj.description()

        