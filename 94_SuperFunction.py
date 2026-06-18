class ParentDemo:

    def __init__(self,msg):
        self.message = msg

    def showMessage(self):
        print(self.message)

class ChildDemo(ParentDemo):
    
    def __init__(self, msg):
        super().__init__(msg)

obj = ChildDemo("Hello Rohan")
obj.showMessage()