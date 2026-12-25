class shape():
    def __init__(self,name,area,color):
        self.nm=name
        self.ar=area
        self.col=color
    def area(self):
        print("the name is {} and arae is {} and color is {}".format(self.nm,self.ar,self.col))
class Traingle(shape):
    def __init__(self,name,area,color,perimeter):
        super().__init__(name,area,color)
        self.per=perimeter
    def peri(self):
        print("the per is {}".format(self.per))
s=shape('rect',20,"blue")
s.area()
s1=shape('rect',20,"blue")
s1.area()
s1=Traingle('rect',20,"blue",40)
s1.peri()
    