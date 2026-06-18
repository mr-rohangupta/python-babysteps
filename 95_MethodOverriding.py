from abc import ABC, abstractmethod

class shape(ABC):

    @abstractmethod
    def draw(self):
        "Abstract Method"
        return
    
class Circle(shape):

    def draw(self):
        super().draw()
        print("Draw a circle")
        return

class rectange(shape):

    def draw(self):
        super().draw()
        print("Draw a rectange")
        return

shapes = [Circle(), rectange()]

for shp in shapes:
    shp.draw()
