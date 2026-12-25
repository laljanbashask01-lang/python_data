class shape:
    name='tria'
    color='blue'
    def new(self):
        print(f"{self.name} is {self.color}")
b=shape()
c=shape()
d=shape()
b.name='rect'
b.color='red'
c.name='square'
c.color='white'
c.new()
b.new()
d.new()

