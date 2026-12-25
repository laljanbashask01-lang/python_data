class veh:
    def __init__(self,name,color,no):
        self._name=name
        self._color=color
        self.no=no
    def details(self):#access the attributes
        print("the name of car is {} and color {} and no is {}".format(self._name,self._color,self.no))
vehicle1=veh('audi','black',1234)
vehicle1.details()
        