from dataclasses import dataclass, field

@dataclass
class shape:
    name: str
    color: str

@dataclass
class circle(shape):
    radius: float
    
    def area(self):
        return 3.14 * self.radius**2

s = shape('circle', 'blue')
c = circle('square', 'blue', 3)
print(c.area())
print(s.name)