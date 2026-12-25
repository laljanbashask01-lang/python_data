class shape:
    def __init__(self,name,width,color):
        self.nm=name
        self.ar=width
        self.clr=color
    def area(self):
        print('the area is {}'.format(self.width))
class Triangle(shape):
    def __init__(self,name,width,color,height):
        super().__init__(name,width,color)
        self.ht=height
    def a1(self):
        print('area is good')
s=shape('rect',20,'blue')
t=Triangle('tri', 30, 'green', 40)
print(t.a1())
print(s.nm)
print(s.ar)
print(s.area)



        
