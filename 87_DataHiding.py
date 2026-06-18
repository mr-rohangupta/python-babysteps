class CounterDemo:
    __secretCount = 0

    def count(self):
        self.__secretCount += 1
        print (self.__secretCount)

counter = CounterDemo()

counter.count()
counter.count()
print("The only way to get the name is :", counter._CounterDemo__secretCount)
print("Trying to print Counter Demo using class name ",CounterDemo.__secretCount)
print (counter.__secretCount)
