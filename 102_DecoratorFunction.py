def function_decorator(Wrapped):
    class Wrapper:
        def __init__(self,x):
            self.wrap = Wrapped(x)

        def print_name(self):
            return self.wrap.name
        
    return Wrapper

@function_decorator
class Wrapped:
    def __init__(self,x):
        self.name = x

object = Wrapped("Rohan Gupta")
print(object.print_name())