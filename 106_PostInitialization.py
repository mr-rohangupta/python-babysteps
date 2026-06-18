from dataclasses import dataclass

@dataclass
class Rectange:
    width: float
    height: float
    area: float = 0.0


    def __post_init__(self):
        self.area = self.height * self.width

r = Rectange(5.0,10.0)

print(r)

print(f"Area of Rectange : {r.area}")