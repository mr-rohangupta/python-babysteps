class Singleton:

    __uniqueInstance = None

    @staticmethod
    def createInstance():
        if Singleton.__uniqueInstance == None:
            Singleton()
        return Singleton.__uniqueInstance
    
    def __init__(self):
        if Singleton.__uniqueInstance != None:
            raise Exception("Object Exist")
        else:
            Singleton.__uniqueInstance = self

firstObject = Singleton.createInstance()
print(firstObject)
secondObject = Singleton.createInstance()
print(secondObject)