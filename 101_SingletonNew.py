class SingletonNew:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            print("Creating new Object")
            cls._instance = super(SingletonNew, cls).__new__(cls)
        return cls._instance
    
object1 = SingletonNew()
print(object1)

object2 = SingletonNew()
print(object2)